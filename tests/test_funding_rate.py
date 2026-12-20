"""Local (mocked) tests for the FundingRate client. No API key / network."""

import re
import responses
import pandas as pd
import pytest
from urllib.parse import urlparse, parse_qs

from datamaxi.resources.funding_rate import FundingRate
from datamaxi.error import ClientError, ServerError
from tests.util import mock_http_response

BASE_URL = "https://api.datamaxiplus.com"

_HISTORY = {"data": [{"d": "1700000000", "r": "0.0001"}]}
_LATEST = {"d": "1700000000", "r": "0.0001", "symbol": "BTC-USDT"}


def _client():
    return FundingRate(api_key="key", base_url=BASE_URL)


def _qs(call):
    return parse_qs(urlparse(call.request.url).query)


@mock_http_response(responses.GET, "/api/v1/funding-rate/history", _HISTORY)
def test_history_returns_dataframe_and_next():
    df, next_request = _client().history(exchange="binance", symbol="BTC-USDT")
    assert isinstance(df, pd.DataFrame)
    assert callable(next_request)
    assert "r" in df.columns


@responses.activate
def test_history_sends_query_params():
    responses.add(
        responses.GET,
        re.compile(".*/api/v1/funding-rate/history.*"),
        json=_HISTORY,
        status=200,
    )
    _client().history(exchange="binance", symbol="BTC-USDT", limit=50)
    qs = _qs(responses.calls[0])
    assert qs["exchange"] == ["binance"]
    assert qs["symbol"] == ["BTC-USDT"]
    assert qs["limit"] == ["50"]
    assert qs["sort"] == ["desc"]
    assert "from" not in qs and "to" not in qs


@mock_http_response(responses.GET, "/api/v1/funding-rate/latest", _LATEST)
def test_latest_returns_dataframe():
    df = _client().latest(exchange="binance", symbol="BTC-USDT")
    assert isinstance(df, pd.DataFrame)
    assert df.iloc[0]["symbol"] == "BTC-USDT"


@mock_http_response(
    responses.GET, "/api/v1/funding-rate/exchanges", ["binance", "bybit"]
)
def test_exchanges_returns_list():
    assert _client().exchanges() == ["binance", "bybit"]


@mock_http_response(
    responses.GET, "/api/v1/funding-rate/symbols", ["BTC-USDT", "ETH-USDT"]
)
def test_symbols_returns_list():
    assert _client().symbols(exchange="binance") == ["BTC-USDT", "ETH-USDT"]


@mock_http_response(
    responses.GET,
    "/api/v1/funding-rate/history",
    {"error": "bad request"},
    http_status=400,
)
def test_history_client_error():
    with pytest.raises(ClientError):
        _client().history(exchange="binance", symbol="BTC-USDT")


@mock_http_response(
    responses.GET, "/api/v1/funding-rate/latest", {"error": "boom"}, http_status=500
)
def test_latest_server_error():
    with pytest.raises(ServerError):
        _client().latest(exchange="binance", symbol="BTC-USDT")


_GAPS = {
    "data": [
        {
            "id": "BTC",
            "gap": 0.0004,
            "annualizedEdge": 0.43,
            "venueCount": 9,
            "intervalMismatch": False,
            "token": {"id": "BTC", "symbol": "BTC", "name": "Bitcoin", "icon": ""},
            "shortLeg": {"exchangeId": "bybit", "rate": 0.0003},
            "longLeg": {"exchangeId": "okx", "rate": -0.0001},
        }
    ],
    "page": 1,
    "limit": 50,
    "total": 1,
    "sort": "desc",
    "time_range": "now",
    "days": 0,
}


@responses.activate
def test_gaps_defaults_are_the_registry_defaults():
    responses.add(
        responses.GET,
        re.compile(".*/api/v1/funding-rate/gaps.*"),
        json=_GAPS,
        status=200,
    )
    res = _client().gaps()
    assert res == _GAPS
    # Unset args are filled from the registry (= backend) defaults; no filters.
    assert _qs(responses.calls[0]) == {
        "time_range": ["now"],
        "sort_key": ["apr"],
        "sort": ["desc"],
        "page": ["1"],
        "limit": ["50"],
        "currency": ["USD"],
        "conversion_base": ["USDT"],
    }


@responses.activate
def test_gaps_sends_all_params():
    responses.add(
        responses.GET,
        re.compile(".*/api/v1/funding-rate/gaps.*"),
        json=_GAPS,
        status=200,
    )
    _client().gaps(
        time_range="-7d",
        sort_key="gap",
        sort="asc",
        page=2,
        limit=10,
        query="btc",
        exchanges="binance,bybit",
        min_gap=0.001,
        min_apr=0.1,
        min_venues=3,
        min_source_volume=1e6,
        min_target_volume=2e6,
        currency="KRW",
        conversion_base="USD",
    )
    qs = _qs(responses.calls[0])
    assert qs == {
        "time_range": ["-7d"],
        "sort_key": ["gap"],
        "sort": ["asc"],
        "page": ["2"],
        "limit": ["10"],
        "query": ["btc"],
        "exchanges": ["binance,bybit"],
        "min_gap": ["0.001"],
        "min_apr": ["0.1"],
        "min_venues": ["3"],
        "min_source_volume": ["1000000.0"],
        "min_target_volume": ["2000000.0"],
        "currency": ["KRW"],
        "conversion_base": ["USD"],
    }


@pytest.mark.parametrize(
    "kwargs",
    [
        {"page": 0},
        {"limit": 0},
        {"time_range": "-2d"},
        {"sort_key": "volume"},
        {"sort": "up"},
        {"currency": "EUR"},
        {"conversion_base": "USDC"},
    ],
)
def test_gaps_rejects_invalid_args(kwargs):
    with pytest.raises(ValueError):
        _client().gaps(**kwargs)


def test_gaps_enums_match_registry():
    from datamaxi._endpoints import ENDPOINTS
    from datamaxi.resources import funding_rate as fr

    params = ENDPOINTS["funding_rate_gaps"]["params"]
    assert set(fr.GAPS_TIME_RANGES) == set(params["time_range"]["enum"])
    assert set(fr.GAPS_SORT_KEYS) == set(params["sort_key"]["enum"])
    assert set(fr.GAPS_CURRENCIES) == set(params["currency"]["enum"])
    assert set(fr.GAPS_CONVERSION_BASES) == set(params["conversion_base"]["enum"])
