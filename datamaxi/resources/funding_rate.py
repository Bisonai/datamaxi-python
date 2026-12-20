from __future__ import annotations

from typing import Any, Callable, Dict, Tuple, List, Union, Optional, TYPE_CHECKING
from datamaxi.api import Resource
from datamaxi.lib.utils import check_required_parameter
from datamaxi.lib.utils import check_required_parameters
from datamaxi.resources.utils import assemble_params, convert_data_to_data_frame
from datamaxi.resources.responses import FundingHistoryResponse, LatestFundingRate
from datamaxi.lib.constants import ASC, DESC, SortOrder

if TYPE_CHECKING:
    import pandas as pd

GAPS_TIME_RANGES = ("now", "-1d", "-7d", "-30d")
GAPS_SORT_KEYS = ("apr", "gap", "venues")
GAPS_CURRENCIES = ("USD", "KRW")
GAPS_CONVERSION_BASES = ("USD", "USDT")


def build_funding_rate_gaps_params(
    time_range: Optional[str] = None,
    sort_key: Optional[str] = None,
    sort: Optional[SortOrder] = None,
    page: int = 1,
    limit: int = 50,
    query: Optional[str] = None,
    exchanges: Optional[str] = None,
    min_gap: Optional[float] = None,
    min_apr: Optional[float] = None,
    min_venues: Optional[int] = None,
    min_source_volume: Optional[float] = None,
    min_target_volume: Optional[float] = None,
    currency: Optional[str] = None,
    conversion_base: Optional[str] = None,
) -> Dict[str, Any]:
    """Validate and assemble the ``funding_rate_gaps`` query params.

    Transport-agnostic (no request is made here) so the sync and async
    ``gaps`` methods share the exact same validation and param building (#154).
    Unset (None) params are omitted, so the backend defaults apply.
    """
    if page < 1:
        raise ValueError("page must be greater than 0")
    if limit < 1:
        raise ValueError("limit must be greater than 0")
    if time_range is not None and time_range not in GAPS_TIME_RANGES:
        raise ValueError(f"time_range must be one of {GAPS_TIME_RANGES}")
    if sort_key is not None and sort_key not in GAPS_SORT_KEYS:
        raise ValueError(f"sort_key must be one of {GAPS_SORT_KEYS}")
    if sort is not None and sort not in (ASC, DESC):
        raise ValueError("sort must be either asc or desc")
    if currency is not None and currency not in GAPS_CURRENCIES:
        raise ValueError(f"currency must be one of {GAPS_CURRENCIES}")
    if conversion_base is not None and conversion_base not in GAPS_CONVERSION_BASES:
        raise ValueError(f"conversion_base must be one of {GAPS_CONVERSION_BASES}")
    return assemble_params(
        ("time_range", time_range),
        ("sort_key", sort_key),
        ("sort", sort),
        ("page", page),
        ("limit", limit),
        ("query", query),
        ("exchanges", exchanges),
        ("min_gap", min_gap),
        ("min_apr", min_apr),
        ("min_venues", min_venues),
        ("min_source_volume", min_source_volume),
        ("min_target_volume", min_target_volume),
        ("currency", currency),
        ("conversion_base", conversion_base),
    )


class FundingRate(Resource):
    """Client to fetch funding rate data from DataMaxi+ API."""

    def __init__(self, api_key=None, **kwargs: Any):
        """Initialize funding rate client.

        Args:
            api_key (str): The DataMaxi+ API key
            **kwargs: Keyword arguments used by `datamaxi.api.API`.
        """
        super().__init__(api_key, **kwargs)

    def history(
        self,
        exchange: str,
        symbol: str,
        page: int = 1,
        limit: int = 1000,
        fromDateTime: Optional[str] = None,
        toDateTime: Optional[str] = None,
        sort: SortOrder = DESC,
        pandas: bool = True,
    ) -> Union[Tuple[pd.DataFrame, Callable], Tuple[FundingHistoryResponse, Callable]]:
        """Fetch historical funding rate data

        `GET /api/v1/funding-rate/history`

        <https://docs.datamaxiplus.com/rest/cex/funding-rate/historical-funding-rate>

        Args:
            exchange (str): Exchange name
            symbol (str): Symbol name
            page (int): Page number
            limit (int): Limit of data
            fromDateTime (str): Start date and time (accepts format "2006-01-02 15:04:05" or "2006-01-02")
            toDateTime (str): End date and time (accepts format "2006-01-02 15:04:05" or "2006-01-02")
            sort (str): Sort order
            pandas (bool): Return data as pandas DataFrame

        Returns:
            Historical funding rate data in pandas DataFrame and next request function
        """
        check_required_parameters(
            [
                [exchange, "exchange"],
                [symbol, "symbol"],
            ]
        )

        if page < 1:
            raise ValueError("page must be greater than 0")

        if limit < 1:
            raise ValueError("limit must be greater than 0")

        if fromDateTime is not None and toDateTime is not None:
            raise ValueError(
                "fromDateTime and toDateTime cannot be set at the same time"
            )

        if sort not in [ASC, DESC]:
            raise ValueError("sort must be either asc or desc")

        res = self.request_endpoint(
            "funding_rate_history",
            exchange=exchange,
            symbol=symbol,
            page=page,
            limit=limit,
            sort=sort,
            **{"from": fromDateTime, "to": toDateTime},
        )
        if res["data"] is None or len(res["data"]) == 0:
            raise ValueError("no data found")

        def next_request():
            return self.history(
                exchange,
                symbol,
                page + 1,
                limit,
                fromDateTime,
                toDateTime,
                sort,
                pandas,
            )

        if pandas:
            df = convert_data_to_data_frame(res["data"])
            return df, next_request
        else:
            return res, next_request

    def latest(
        self,
        exchange: Optional[str] = None,
        symbol: Optional[str] = None,
        pandas: bool = True,
    ) -> Union[pd.DataFrame, LatestFundingRate]:
        """Fetch latest funding rate data

        `GET /api/v1/funding-rate/latest`

        <https://docs.datamaxiplus.com/rest/cex/funding-rate/latest-funding-rate>

        Args:
            exchange (str): exchange name
            symbol (str): Symbol name
            pandas (bool): Return data as pandas DataFrame

        Returns:
            Latest funding rate data in pandas DataFrame or dict response
        """
        res = self.request_endpoint(
            "funding_rate_latest", exchange=exchange, symbol=symbol
        )

        if pandas:
            import pandas as pd

            df = pd.DataFrame([res])
            df = df.set_index("d")
            return df
        else:
            return res

    def exchanges(self) -> List[str]:
        """Fetch supported exchanges for funding rate endpoints.

        `GET /api/v1/funding-rate/exchanges`

        <https://docs.datamaxiplus.com/rest/cex/funding-rate/exchanges>

        Returns:
            List of supported exchanges
        """
        return self.request_endpoint("funding_rate_exchanges")

    def symbols(self, exchange: str) -> List[str]:
        """Fetch supported symbols for funding rate endpoints.

        `GET /api/v1/funding-rate/symbols`

        <https://docs.datamaxiplus.com/rest/cex/funding-rate/symbols>

        Args:
            exchange (str): Exchange name

        Returns:
            List of supported symbols
        """
        check_required_parameter(exchange, "exchange")
        return self.request_endpoint("funding_rate_symbols", exchange=exchange)

    def gaps(
        self,
        time_range: Optional[str] = None,
        sort_key: Optional[str] = None,
        sort: Optional[SortOrder] = None,
        page: int = 1,
        limit: int = 50,
        query: Optional[str] = None,
        exchanges: Optional[str] = None,
        min_gap: Optional[float] = None,
        min_apr: Optional[float] = None,
        min_venues: Optional[int] = None,
        min_source_volume: Optional[float] = None,
        min_target_volume: Optional[float] = None,
        currency: Optional[str] = None,
        conversion_base: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Fetch funding rate gaps between exchanges, per token.

        `GET /api/v1/funding-rate/gaps`

        Each row pairs the exchange with the highest funding rate (short leg)
        and the one with the lowest (long leg) for one token. Unset params use
        the backend defaults.

        Args:
            time_range (str): ``now`` (live rates, default) or total settled
                funding over ``-1d``, ``-7d`` or ``-30d``
            sort_key (str): ``apr`` (annualized edge, default), ``gap`` or ``venues``
            sort (str): ``desc`` (default) or ``asc``
            page (int): Page number
            limit (int): Page size (default 50)
            query (str): Case-insensitive match on token symbol or name
            exchanges (str): Comma-separated exchanges to compare; omit for all
            min_gap (float): Minimum gap as a fraction (0.001 = 0.1%)
            min_apr (float): Minimum annualized edge as a fraction
            min_venues (int): Minimum number of exchanges with a usable rate
            min_source_volume (float): Minimum 24h volume on the short side, in ``currency``
            min_target_volume (float): Minimum 24h volume on the long side, in ``currency``
            currency (str): ``USD`` (default) or ``KRW``, for price and volume
            conversion_base (str): ``USDT`` (default) or ``USD``

        Returns:
            Dict with ``data`` (rows), ``page``, ``limit``, ``total``, ``sort``,
            ``time_range`` and ``days``
        """
        params = build_funding_rate_gaps_params(
            time_range=time_range,
            sort_key=sort_key,
            sort=sort,
            page=page,
            limit=limit,
            query=query,
            exchanges=exchanges,
            min_gap=min_gap,
            min_apr=min_apr,
            min_venues=min_venues,
            min_source_volume=min_source_volume,
            min_target_volume=min_target_volume,
            currency=currency,
            conversion_base=conversion_base,
        )
        return self.request_endpoint("funding_rate_gaps", **params)
