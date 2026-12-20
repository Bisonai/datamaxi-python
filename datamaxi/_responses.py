"""
Auto-generated typed response models from openapi.yaml.
DO NOT EDIT — regenerate with: make python

Hint-only dataclasses describing the typed JSON returned by the data endpoints.
Attribute names use the friendly / snake_case form; ``from_dict`` maps the raw
wire keys onto them and tolerates missing fields (a drifted or partial payload
yields zero-valued attributes rather than raising) — the Python analogue of the
generated Rust structs' ``#[serde(default)]``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, List, Optional  # noqa: F401


def _as_model(model, value):
    """Build a nested response model, tolerating a missing/non-object value."""
    return model.from_dict(value) if isinstance(value, dict) else None


def _as_models(model, value):
    """Build a list of nested response models, tolerating missing items."""
    return [model.from_dict(x) for x in value or [] if isinstance(x, dict)]


@dataclass
class CexAnnouncementsResponse:
    # specifies the exchanges of the announcements
    category: List[str] = field(default_factory=list)
    # `Data` specifies an array of the announcements
    data: List[CexAnnouncementsView] = field(default_factory=list)
    # specifies the categories of the announcements
    exchange: List[str] = field(default_factory=list)
    key: Optional[str] = None
    limit: int = 0
    page: int = 0
    sort: str = ""
    total: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> CexAnnouncementsResponse:
        return cls(
            category=data.get("category") or [],
            data=_as_models(CexAnnouncementsView, data.get("data")),
            exchange=data.get("exchange") or [],
            key=data.get("key"),
            limit=data.get("limit", 0),
            page=data.get("page", 0),
            sort=data.get("sort", ""),
            total=data.get("total", 0),
        )


@dataclass
class CexAnnouncementsView:
    # specifies the category of the announcement
    category: str = ""
    # specifies the date of the announcement
    timestamp: int = 0
    # specifies the exchange of the announcement
    exchange: str = ""
    # specifies the summary of the announcement
    summary: str = ""
    # specifies the title of the announcement
    title: str = ""
    # specifies the URL of the announcement
    url: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> CexAnnouncementsView:
        return cls(
            category=data.get("c", ""),
            timestamp=data.get("d", 0),
            exchange=data.get("e", ""),
            summary=data.get("s", ""),
            title=data.get("t", ""),
            url=data.get("u", ""),
        )


@dataclass
class CexCandleResponse:
    currency: str = ""
    data: List[CexCandleView] = field(default_factory=list)
    exchange: str = ""
    interval: str = ""
    market: str = ""
    symbol: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> CexCandleResponse:
        return cls(
            currency=data.get("currency", ""),
            data=_as_models(CexCandleView, data.get("data")),
            exchange=data.get("exchange", ""),
            interval=data.get("interval", ""),
            market=data.get("market", ""),
            symbol=data.get("symbol", ""),
        )


@dataclass
class CexCandleView:
    # specifies close price of the candle
    close: float = 0.0
    # specifies the opening date and time of candle
    timestamp: int = 0
    # specifies high price of the candle
    high: float = 0.0
    # specifies low price of the candle
    low: float = 0.0
    # specifies open price of the candle
    open: float = 0.0
    # specifies trading volume (base token) of the candle
    volume: float = 0.0
    # specifies trading volume of the candle in the requested fiat, estimated as base token volume x close price
    vfiat: float = 0.0

    @classmethod
    def from_dict(cls, data: dict) -> CexCandleView:
        return cls(
            close=data.get("c", 0.0),
            timestamp=data.get("d", 0),
            high=data.get("h", 0.0),
            low=data.get("l", 0.0),
            open=data.get("o", 0.0),
            volume=data.get("v", 0.0),
            vfiat=data.get("vfiat", 0.0),
        )


@dataclass
class CexTokenUpdatesResponse:
    # `data` specifies an array of the token updates
    data: List[CexTokenUpdatesView] = field(default_factory=list)
    key: Optional[str] = None
    limit: int = 0
    page: int = 0
    sort: str = ""
    total: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> CexTokenUpdatesResponse:
        return cls(
            data=_as_models(CexTokenUpdatesView, data.get("data")),
            key=data.get("key"),
            limit=data.get("limit", 0),
            page=data.get("page", 0),
            sort=data.get("sort", ""),
            total=data.get("total", 0),
        )


@dataclass
class CexTokenUpdatesView:
    # Specifies the base token
    base: str = ""
    # Specifies the timestamp
    timestamp: int = 0
    # Specifies the exchange
    exchange: str = ""
    # Specifies the market
    market: str = ""
    # Specifies the quote token
    quote: str = ""
    # Specifies the type of the token update (listed or delisted)
    update_type: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> CexTokenUpdatesView:
        return cls(
            base=data.get("b", ""),
            timestamp=data.get("d", 0),
            exchange=data.get("e", ""),
            market=data.get("m", ""),
            quote=data.get("q", ""),
            update_type=data.get("t", ""),
        )


@dataclass
class ForexResponse:
    # specifies the unix timestamp of the forex rate
    timestamp: int = 0
    # specifies the forex rate
    rate: float = 0.0
    # specifies the name of the forex symbol
    symbol: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> ForexResponse:
        return cls(
            timestamp=data.get("d", 0),
            rate=data.get("r", 0.0),
            symbol=data.get("s", ""),
        )


@dataclass
class FundingRateGapsLeg:
    exchange_id: str = ""
    icon: str = ""
    interval_hours: Optional[int] = None
    name: str = ""
    price: Optional[float] = None
    # funding rate as a fraction: the live rate per interval, or the total settled over the window
    rate: float = 0.0
    url: str = ""
    volume24h: Optional[float] = None

    @classmethod
    def from_dict(cls, data: dict) -> FundingRateGapsLeg:
        return cls(
            exchange_id=data.get("exchangeId", ""),
            icon=data.get("icon", ""),
            interval_hours=data.get("intervalHours"),
            name=data.get("name", ""),
            price=data.get("price"),
            rate=data.get("rate", 0.0),
            url=data.get("url", ""),
            volume24h=data.get("volume24h"),
        )


@dataclass
class FundingRateGapsResponse:
    data: List[FundingRateGapsRow] = field(default_factory=list)
    # window length in days, 0 for now
    days: int = 0
    limit: int = 0
    page: int = 0
    # resolved sort order
    sort: str = ""
    time_range: str = ""
    # number of tokens matching the filters, across all pages
    total: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> FundingRateGapsResponse:
        return cls(
            data=_as_models(FundingRateGapsRow, data.get("data")),
            days=data.get("days", 0),
            limit=data.get("limit", 0),
            page=data.get("page", 0),
            sort=data.get("sort", ""),
            time_range=data.get("time_range", ""),
            total=data.get("total", 0),
        )


@dataclass
class FundingRateGapsRow:
    # gap scaled to a year, taking each side's funding interval into account
    annualized_edge: float = 0.0
    # shortLeg.rate - longLeg.rate as a fraction (0.01 = 1%)
    gap: float = 0.0
    id: str = ""
    # true when the two sides settle at different intervals
    interval_mismatch: bool = False
    # exchange with the lowest rate: the side to go long on
    long_leg: Optional[FundingRateGapsLeg] = None
    # exchange with the highest rate: the side to short
    short_leg: Optional[FundingRateGapsLeg] = None
    token: Optional[FundingRateGapsToken] = None
    # number of exchanges with a usable rate for the token
    venue_count: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> FundingRateGapsRow:
        return cls(
            annualized_edge=data.get("annualizedEdge", 0.0),
            gap=data.get("gap", 0.0),
            id=data.get("id", ""),
            interval_mismatch=data.get("intervalMismatch", False),
            long_leg=_as_model(FundingRateGapsLeg, data.get("longLeg")),
            short_leg=_as_model(FundingRateGapsLeg, data.get("shortLeg")),
            token=_as_model(FundingRateGapsToken, data.get("token")),
            venue_count=data.get("venueCount", 0),
        )


@dataclass
class FundingRateGapsToken:
    icon: str = ""
    id: str = ""
    name: str = ""
    symbol: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> FundingRateGapsToken:
        return cls(
            icon=data.get("icon", ""),
            id=data.get("id", ""),
            name=data.get("name", ""),
            symbol=data.get("symbol", ""),
        )


@dataclass
class FundingRateHistoryResponse:
    data: List[FundingRateHistoryView] = field(default_factory=list)
    exchange: str = ""
    limit: int = 0
    page: int = 0
    sort: str = ""
    symbol: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> FundingRateHistoryResponse:
        return cls(
            data=_as_models(FundingRateHistoryView, data.get("data")),
            exchange=data.get("exchange", ""),
            limit=data.get("limit", 0),
            page=data.get("page", 0),
            sort=data.get("sort", ""),
            symbol=data.get("symbol", ""),
        )


@dataclass
class FundingRateHistoryView:
    # specifies the date and time in UNIX timestamp format
    timestamp: int = 0
    # specifies the funding rate
    funding_rate: Optional[float] = None

    @classmethod
    def from_dict(cls, data: dict) -> FundingRateHistoryView:
        return cls(
            timestamp=data.get("d", 0),
            funding_rate=data.get("f"),
        )


@dataclass
class FundingRateLatestResponse:
    # Specifies the base
    base: str = ""
    # Specifies the timestamp
    timestamp: int = 0
    # Specifies the exchange
    exchange: str = ""
    # Specifies the funding rate
    funding_rate: Optional[float] = None
    # Specifies the interval hours
    interval_hours: Optional[int] = None
    # Specifies the token id
    token_id: str = ""
    # Specifies the quote
    quote: str = ""
    # Specifies the symbol
    symbol: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> FundingRateLatestResponse:
        return cls(
            base=data.get("b", ""),
            timestamp=data.get("d", 0),
            exchange=data.get("e", ""),
            funding_rate=data.get("f"),
            interval_hours=data.get("i"),
            token_id=data.get("id", ""),
            quote=data.get("q", ""),
            symbol=data.get("s", ""),
        )


@dataclass
class IndexPriceResponse:
    data: List[IndexPriceView] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> IndexPriceResponse:
        return cls(
            data=_as_models(IndexPriceView, data.get("data")),
        )


@dataclass
class IndexPriceView:
    price: float = 0.0
    timestamp: int = 0
    volume: float = 0.0

    @classmethod
    def from_dict(cls, data: dict) -> IndexPriceView:
        return cls(
            price=data.get("price", 0.0),
            timestamp=data.get("timestamp", 0),
            volume=data.get("volume", 0.0),
        )


@dataclass
class LiquidationEntry:
    base: str = ""
    exchange: str = ""
    price: float = 0.0
    price_usd: Optional[float] = None
    quote: str = ""
    side: str = ""
    symbol: str = ""
    timestamp: int = 0
    token_id: str = ""
    volume: float = 0.0
    volume_usd: Optional[float] = None

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationEntry:
        return cls(
            base=data.get("base", ""),
            exchange=data.get("exchange", ""),
            price=data.get("price", 0.0),
            price_usd=data.get("priceUsd"),
            quote=data.get("quote", ""),
            side=data.get("side", ""),
            symbol=data.get("symbol", ""),
            timestamp=data.get("timestamp", 0),
            token_id=data.get("tokenId", ""),
            volume=data.get("volume", 0.0),
            volume_usd=data.get("volumeUsd"),
        )


@dataclass
class LiquidationFeedEntry:
    base: str = ""
    exchange: str = ""
    price: float = 0.0
    price_usd: Optional[float] = None
    quote: str = ""
    side: str = ""
    symbol: str = ""
    timestamp: int = 0
    token_id: str = ""
    volume: float = 0.0
    volume_usd: Optional[float] = None

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationFeedEntry:
        return cls(
            base=data.get("base", ""),
            exchange=data.get("exchange", ""),
            price=data.get("price", 0.0),
            price_usd=data.get("priceUsd"),
            quote=data.get("quote", ""),
            side=data.get("side", ""),
            symbol=data.get("symbol", ""),
            timestamp=data.get("timestamp", 0),
            token_id=data.get("tokenId", ""),
            volume=data.get("volume", 0.0),
            volume_usd=data.get("volumeUsd"),
        )


@dataclass
class LiquidationFeedResponse:
    data: List[LiquidationFeedEntry] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationFeedResponse:
        return cls(
            data=_as_models(LiquidationFeedEntry, data.get("data")),
        )


@dataclass
class LiquidationHeatmapCell:
    base: str = ""
    exchange: str = ""
    long_usd: float = 0.0
    short_usd: float = 0.0
    token_id: str = ""
    total_usd: float = 0.0

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationHeatmapCell:
        return cls(
            base=data.get("base", ""),
            exchange=data.get("exchange", ""),
            long_usd=data.get("longUsd", 0.0),
            short_usd=data.get("shortUsd", 0.0),
            token_id=data.get("tokenId", ""),
            total_usd=data.get("totalUsd", 0.0),
        )


@dataclass
class LiquidationHeatmapExchangesummary:
    exchange: str = ""
    long_usd: float = 0.0
    short_usd: float = 0.0
    total_usd: float = 0.0

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationHeatmapExchangesummary:
        return cls(
            exchange=data.get("exchange", ""),
            long_usd=data.get("longUsd", 0.0),
            short_usd=data.get("shortUsd", 0.0),
            total_usd=data.get("totalUsd", 0.0),
        )


@dataclass
class LiquidationHeatmapResponse:
    # (top tokens) × (all exchanges with data)
    cells: List[LiquidationHeatmapCell] = field(default_factory=list)
    # sorted desc, includes only venues with data
    exchanges: List[LiquidationHeatmapExchangesummary] = field(default_factory=list)
    # ms
    generated_at: int = 0
    grand_total: float = 0.0
    # top N by TotalUsd desc
    tokens: List[LiquidationHeatmapTokensummary] = field(default_factory=list)
    # "1h" | "4h" | "24h"
    window: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationHeatmapResponse:
        return cls(
            cells=_as_models(LiquidationHeatmapCell, data.get("cells")),
            exchanges=_as_models(
                LiquidationHeatmapExchangesummary, data.get("exchanges")
            ),
            generated_at=data.get("generatedAt", 0),
            grand_total=data.get("grandTotal", 0.0),
            tokens=_as_models(LiquidationHeatmapTokensummary, data.get("tokens")),
            window=data.get("window", ""),
        )


@dataclass
class LiquidationHeatmapTokensummary:
    base: str = ""
    long_usd: float = 0.0
    name: str = ""
    short_usd: float = 0.0
    symbol: str = ""
    token_id: str = ""
    total_usd: float = 0.0

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationHeatmapTokensummary:
        return cls(
            base=data.get("base", ""),
            long_usd=data.get("longUsd", 0.0),
            name=data.get("name", ""),
            short_usd=data.get("shortUsd", 0.0),
            symbol=data.get("symbol", ""),
            token_id=data.get("tokenId", ""),
            total_usd=data.get("totalUsd", 0.0),
        )


@dataclass
class LiquidationMapAssumptions:
    entry_samples: int = 0
    entry_window: str = ""
    long_share_of_oi: float = 0.0
    mmr: float = 0.0
    tiers: List[LiquidationMapTierassumption] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationMapAssumptions:
        return cls(
            entry_samples=data.get("entrySamples", 0),
            entry_window=data.get("entryWindow", ""),
            long_share_of_oi=data.get("longShareOfOi", 0.0),
            mmr=data.get("mmr", 0.0),
            tiers=_as_models(LiquidationMapTierassumption, data.get("tiers")),
        )


@dataclass
class LiquidationMapBucket:
    l100x_usd: float = 0.0
    l10x_usd: float = 0.0
    l25x_usd: float = 0.0
    l50x_usd: float = 0.0
    price: float = 0.0
    side: str = ""
    total_usd: float = 0.0

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationMapBucket:
        return cls(
            l100x_usd=data.get("l100xUsd", 0.0),
            l10x_usd=data.get("l10xUsd", 0.0),
            l25x_usd=data.get("l25xUsd", 0.0),
            l50x_usd=data.get("l50xUsd", 0.0),
            price=data.get("price", 0.0),
            side=data.get("side", ""),
            total_usd=data.get("totalUsd", 0.0),
        )


@dataclass
class LiquidationMapResponse:
    assumptions: Optional[LiquidationMapAssumptions] = None
    base: str = ""
    buckets: List[LiquidationMapBucket] = field(default_factory=list)
    cumulative_long_usd: float = 0.0
    cumulative_short_usd: float = 0.0
    current_price: float = 0.0
    exchange: str = ""
    generated_at: int = 0
    quote: str = ""
    symbol: str = ""
    total_oi_usd: float = 0.0

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationMapResponse:
        return cls(
            assumptions=_as_model(LiquidationMapAssumptions, data.get("assumptions")),
            base=data.get("base", ""),
            buckets=_as_models(LiquidationMapBucket, data.get("buckets")),
            cumulative_long_usd=data.get("cumulativeLongUsd", 0.0),
            cumulative_short_usd=data.get("cumulativeShortUsd", 0.0),
            current_price=data.get("currentPrice", 0.0),
            exchange=data.get("exchange", ""),
            generated_at=data.get("generatedAt", 0),
            quote=data.get("quote", ""),
            symbol=data.get("symbol", ""),
            total_oi_usd=data.get("totalOiUsd", 0.0),
        )


@dataclass
class LiquidationMapTierassumption:
    leverage: int = 0
    share: float = 0.0

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationMapTierassumption:
        return cls(
            leverage=data.get("leverage", 0),
            share=data.get("share", 0.0),
        )


@dataclass
class LiquidationResponse:
    data: List[LiquidationEntry] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationResponse:
        return cls(
            data=_as_models(LiquidationEntry, data.get("data")),
        )


@dataclass
class LiquidationStatsBiggest:
    base: str = ""
    exchange: str = ""
    quote: str = ""
    volume_usd: float = 0.0

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationStatsBiggest:
        return cls(
            base=data.get("base", ""),
            exchange=data.get("exchange", ""),
            quote=data.get("quote", ""),
            volume_usd=data.get("volumeUsd", 0.0),
        )


@dataclass
class LiquidationStatsResponse:
    biggest: Optional[LiquidationStatsBiggest] = None
    # number of events
    count: int = 0
    # ms
    generated_at: int = 0
    # round(long/total*100), 0 when empty
    long_ratio: int = 0
    # sell-side
    long_usd: float = 0.0
    # buy-side
    short_usd: float = 0.0
    # long + short
    total: float = 0.0
    # distinct exchanges
    venues: int = 0
    # "1h" | "4h" | "24h" | "7d"
    window: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationStatsResponse:
        return cls(
            biggest=_as_model(LiquidationStatsBiggest, data.get("biggest")),
            count=data.get("count", 0),
            generated_at=data.get("generatedAt", 0),
            long_ratio=data.get("longRatio", 0),
            long_usd=data.get("longUsd", 0.0),
            short_usd=data.get("shortUsd", 0.0),
            total=data.get("total", 0.0),
            venues=data.get("venues", 0),
            window=data.get("window", ""),
        )


@dataclass
class LiquidationSymbolHistoryBucket:
    long_usd: float = 0.0
    price: Optional[float] = None
    short_usd: float = 0.0
    total_usd: float = 0.0
    ts: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationSymbolHistoryBucket:
        return cls(
            long_usd=data.get("longUsd", 0.0),
            price=data.get("price"),
            short_usd=data.get("shortUsd", 0.0),
            total_usd=data.get("totalUsd", 0.0),
            ts=data.get("ts", 0),
        )


@dataclass
class LiquidationSymbolHistoryResponse:
    buckets: List[LiquidationSymbolHistoryBucket] = field(default_factory=list)
    exchange: str = ""
    generated_at: int = 0
    interval: str = ""
    quote: str = ""
    symbol: str = ""
    total_long_usd: float = 0.0
    total_short_usd: float = 0.0
    window: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> LiquidationSymbolHistoryResponse:
        return cls(
            buckets=_as_models(LiquidationSymbolHistoryBucket, data.get("buckets")),
            exchange=data.get("exchange", ""),
            generated_at=data.get("generatedAt", 0),
            interval=data.get("interval", ""),
            quote=data.get("quote", ""),
            symbol=data.get("symbol", ""),
            total_long_usd=data.get("totalLongUsd", 0.0),
            total_short_usd=data.get("totalShortUsd", 0.0),
            window=data.get("window", ""),
        )


@dataclass
class ListingsHistoricalResponse:
    data: List[ListingsHistoricalView] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> ListingsHistoricalResponse:
        return cls(
            data=_as_models(ListingsHistoricalView, data.get("data")),
        )


@dataclass
class ListingsHistoricalView:
    announced_at: int = 0
    base: str = ""
    deposit_at: Optional[int] = None
    exchange: str = ""
    network: Optional[str] = None
    trade_at: Optional[int] = None
    url: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> ListingsHistoricalView:
        return cls(
            announced_at=data.get("announced_at", 0),
            base=data.get("base", ""),
            deposit_at=data.get("deposit_at"),
            exchange=data.get("exchange", ""),
            network=data.get("network"),
            trade_at=data.get("trade_at"),
            url=data.get("url", ""),
        )


@dataclass
class MarginBorrowResponse:
    cross: Any = None
    isolated: Any = None

    @classmethod
    def from_dict(cls, data: dict) -> MarginBorrowResponse:
        return cls(
            cross=data.get("cross"),
            isolated=data.get("isolated"),
        )


@dataclass
class OpenInterestHistoryAggregatedResponse:
    # Data is keyed by exchange id → time-series points ordered by t asc.
    data: Any = None
    exchange_url: Any = None
    token: Optional[TokenDetail] = None

    @classmethod
    def from_dict(cls, data: dict) -> OpenInterestHistoryAggregatedResponse:
        return cls(
            data=data.get("data"),
            exchange_url=data.get("exchange_url"),
            token=_as_model(TokenDetail, data.get("token")),
        )


@dataclass
class OpenInterestListEntry:
    base: str = ""
    exchange: str = ""
    open_interest: float = 0.0
    open_interest_usd: Optional[float] = None
    quote: str = ""
    symbol: str = ""
    timestamp: int = 0
    token_id: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> OpenInterestListEntry:
        return cls(
            base=data.get("base", ""),
            exchange=data.get("exchange", ""),
            open_interest=data.get("openInterest", 0.0),
            open_interest_usd=data.get("openInterestUsd"),
            quote=data.get("quote", ""),
            symbol=data.get("symbol", ""),
            timestamp=data.get("timestamp", 0),
            token_id=data.get("tokenId", ""),
        )


@dataclass
class OpenInterestListResponse:
    data: List[OpenInterestListEntry] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> OpenInterestListResponse:
        return cls(
            data=_as_models(OpenInterestListEntry, data.get("data")),
        )


@dataclass
class OpenInterestOverviewResponse:
    data: List[OpenInterestOverviewView] = field(default_factory=list)
    key: Optional[str] = None
    limit: int = 0
    page: int = 0
    sort: str = ""
    total: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> OpenInterestOverviewResponse:
        return cls(
            data=_as_models(OpenInterestOverviewView, data.get("data")),
            key=data.get("key"),
            limit=data.get("limit", 0),
            page=data.get("page", 0),
            sort=data.get("sort", ""),
            total=data.get("total", 0),
        )


@dataclass
class OpenInterestOverviewView:
    exchanges: Any = None
    id: str = ""
    token: Optional[TokenDetail] = None

    @classmethod
    def from_dict(cls, data: dict) -> OpenInterestOverviewView:
        return cls(
            exchanges=data.get("exchanges"),
            id=data.get("id", ""),
            token=_as_model(TokenDetail, data.get("token")),
        )


@dataclass
class OpenInterestResponse:
    base: str = ""
    exchange: str = ""
    open_interest: float = 0.0
    open_interest_usd: Optional[float] = None
    quote: str = ""
    symbol: str = ""
    timestamp: int = 0
    token_id: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> OpenInterestResponse:
        return cls(
            base=data.get("base", ""),
            exchange=data.get("exchange", ""),
            open_interest=data.get("openInterest", 0.0),
            open_interest_usd=data.get("openInterestUsd"),
            quote=data.get("quote", ""),
            symbol=data.get("symbol", ""),
            timestamp=data.get("timestamp", 0),
            token_id=data.get("tokenId", ""),
        )


@dataclass
class OpenInterestSummaryExchangesummary:
    exchange: str = ""
    open_interest_usd: float = 0.0
    tokens: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> OpenInterestSummaryExchangesummary:
        return cls(
            exchange=data.get("exchange", ""),
            open_interest_usd=data.get("openInterestUsd", 0.0),
            tokens=data.get("tokens", 0),
        )


@dataclass
class OpenInterestSummaryResponse:
    exchanges: List[OpenInterestSummaryExchangesummary] = field(default_factory=list)
    generated_at: int = 0
    grand_total: float = 0.0
    tokens: List[OpenInterestSummaryTokensummary] = field(default_factory=list)
    total_tokens: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> OpenInterestSummaryResponse:
        return cls(
            exchanges=_as_models(
                OpenInterestSummaryExchangesummary, data.get("exchanges")
            ),
            generated_at=data.get("generatedAt", 0),
            grand_total=data.get("grandTotal", 0.0),
            tokens=_as_models(OpenInterestSummaryTokensummary, data.get("tokens")),
            total_tokens=data.get("totalTokens", 0),
        )


@dataclass
class OpenInterestSummaryTokensummary:
    base: str = ""
    icon: str = ""
    name: str = ""
    open_interest_usd: float = 0.0
    symbol: str = ""
    token_id: str = ""
    venues: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> OpenInterestSummaryTokensummary:
        return cls(
            base=data.get("base", ""),
            icon=data.get("icon", ""),
            name=data.get("name", ""),
            open_interest_usd=data.get("openInterestUsd", 0.0),
            symbol=data.get("symbol", ""),
            token_id=data.get("tokenId", ""),
            venues=data.get("venues", 0),
        )


@dataclass
class PremiumDetail:
    bid: str = ""
    # specifies the date and the time in UTC milliseconds
    d: int = 0
    # funding gap which is difference between source and target fundingrate without funding interval consideration
    fg: Optional[float] = None
    # net fundingrate which takes funding interval into account
    nfr: Optional[float] = None
    # specifies the price difference percentage between the source and target exchanges
    pdp: Optional[float] = None
    # specifies the price difference percentage between the source and target exchanges 15m ago
    pdp15m: Optional[float] = None
    # specifies the price difference percentage between the source and target exchanges 1h ago
    pdp1h: Optional[float] = None
    # specifies the price difference percentage between the source and target exchanges 24h ago
    pdp24h: Optional[float] = None
    # specifies the price difference percentage between the source and target exchanges 30m ago
    pdp30m: Optional[float] = None
    # specifies the price difference percentage between the source and target exchanges 4h ago
    pdp4h: Optional[float] = None
    # specifies the price difference percentage between the source and target exchanges 5m ago
    pdp5m: Optional[float] = None
    # sepcifies premium duration
    pmd: Optional[int] = None
    # source ask depth within +2% base
    sad: Optional[float] = None
    # specifies -2% volume depth from source exchange
    sad2p: Optional[float] = None
    # source ask depth within +2% quote
    sadf: Optional[float] = None
    # specifies the base token of the source exchange
    sb: str = ""
    # specifies +2% volume depth from source exchange
    sbd2p: Optional[float] = None
    # for amm source ticker, amm source chain
    sc: Optional[str] = None
    # specifies the source exchange name
    se: str = ""
    # source funding rate
    sfr: Optional[float] = None
    # source funding rate interval, 1 stands for 1 hour
    sfri: Optional[int] = None
    # source fundingrate info timestamp in UTC millisecond
    sfrt: Optional[int] = None
    # specifies highest bid from source exchange
    shb: Optional[float] = None
    # specifies lowest bid from source exchange
    sla: Optional[float] = None
    # specifies the source market type
    sm: str = ""
    # boolean if source exchange margin is supported, returned only for spot market
    sms: Optional[bool] = None
    # source next distribution time in UTC milliseconds
    snd: Optional[int] = None
    # Open Interest snapshot — USD-denominated. Source and target sides.
    soi: Optional[float] = None
    # OI % change over rolling 1h / 4h / 24h windows.
    soich1h: Optional[float] = None
    soich24h: Optional[float] = None
    soich4h: Optional[float] = None
    # OI / 24h USD quote volume. Crude "leverage per turnover" metric.
    soivr: Optional[float] = None
    # specifies the latest price of the source exchange in requested currency
    sp: Optional[float] = None
    # for amm source ticker, amm pool address
    spa: Optional[str] = None
    # specifies the price difference percentage of the source exchange in the last 15m
    spdp15m: Optional[float] = None
    # specifies the price difference percentage of the source exchange in the last 1h
    spdp1h: Optional[float] = None
    # specifies the price difference percentage of the source exchange in the last 24h
    spdp24h: Optional[float] = None
    # specifies the price difference percentage of the source exchange in the last 30m
    spdp30m: Optional[float] = None
    # specifies the price difference percentage of the source exchange in the last 4h
    spdp4h: Optional[float] = None
    # specifies the price difference percentage of the source exchange in the last 5m
    spdp5m: Optional[float] = None
    # specifies the quote token of the source exchange
    sq: str = ""
    # specifies the date and the time of source ticker in UTC milliseconds
    st: int = 0
    # specifies the trading volume of the source exchange in the last 24 hours in requested currency
    sv: Optional[float] = None
    # transferable, null if unknown
    t: Optional[bool] = None
    # specifies -2% volume depth from target exchange
    tad2p: Optional[float] = None
    # specifies the base token of the target exchange
    tb: str = ""
    # target bid depth within -2% base
    tbd: Optional[float] = None
    # specifies +2% volume depth from target exchange
    tbd2p: Optional[float] = None
    # target bid depth within -2% quote
    tbdf: Optional[float] = None
    # for amm target ticker, amm target chain
    tc: Optional[str] = None
    # specifies the target exchange name
    te: str = ""
    # target funding rate
    tfr: Optional[float] = None
    # target funding rate interval, 1 stands for 1 hour
    tfri: Optional[int] = None
    # target fundingrate info timestamp in UTC millisecond
    tfrt: Optional[int] = None
    # specifies highest bid from target exchange
    thb: Optional[float] = None
    # specifies lowest bid from target exchange
    tla: Optional[float] = None
    # specifies the target market type
    tm: str = ""
    # boolean if target exchange margin is supported, returned only for spot market
    tms: Optional[bool] = None
    # target next distribution time in UTC millisconds
    tnd: Optional[int] = None
    toi: Optional[float] = None
    toich1h: Optional[float] = None
    toich24h: Optional[float] = None
    toich4h: Optional[float] = None
    toivr: Optional[float] = None
    # specifies the latest price of the target exchange
    tp: Optional[float] = None
    # for amm target ticker, amm pool address
    tpa: Optional[str] = None
    # specifies the price difference percentage of the target exchange in the last 15m
    tpdp15m: Optional[float] = None
    # specifies the price difference percentage of the target exchange in the last 1h
    tpdp1h: Optional[float] = None
    # specifies the price difference percentage of the target exchange in the last 24h
    tpdp24h: Optional[float] = None
    # specifies the price difference percentage of the target exchange in the last 30m
    tpdp30m: Optional[float] = None
    # specifies the price difference percentage of the target exchange in the last 4h
    tpdp4h: Optional[float] = None
    # specifies the price difference percentage of the target exchange in the last 5m
    tpdp5m: Optional[float] = None
    # specifies the quote token of the target exchange
    tq: str = ""
    # specifies the date and the time of target ticker in UTC milliseconds
    tt: int = 0
    # specifies the trading volume of the target exchange in the last 24 hours in requested currency
    tv: Optional[float] = None

    @classmethod
    def from_dict(cls, data: dict) -> PremiumDetail:
        return cls(
            bid=data.get("bid", ""),
            d=data.get("d", 0),
            fg=data.get("fg"),
            nfr=data.get("nfr"),
            pdp=data.get("pdp"),
            pdp15m=data.get("pdp15m"),
            pdp1h=data.get("pdp1h"),
            pdp24h=data.get("pdp24h"),
            pdp30m=data.get("pdp30m"),
            pdp4h=data.get("pdp4h"),
            pdp5m=data.get("pdp5m"),
            pmd=data.get("pmd"),
            sad=data.get("sad"),
            sad2p=data.get("sad2p"),
            sadf=data.get("sadf"),
            sb=data.get("sb", ""),
            sbd2p=data.get("sbd2p"),
            sc=data.get("sc"),
            se=data.get("se", ""),
            sfr=data.get("sfr"),
            sfri=data.get("sfri"),
            sfrt=data.get("sfrt"),
            shb=data.get("shb"),
            sla=data.get("sla"),
            sm=data.get("sm", ""),
            sms=data.get("sms"),
            snd=data.get("snd"),
            soi=data.get("soi"),
            soich1h=data.get("soich1h"),
            soich24h=data.get("soich24h"),
            soich4h=data.get("soich4h"),
            soivr=data.get("soivr"),
            sp=data.get("sp"),
            spa=data.get("spa"),
            spdp15m=data.get("spdp15m"),
            spdp1h=data.get("spdp1h"),
            spdp24h=data.get("spdp24h"),
            spdp30m=data.get("spdp30m"),
            spdp4h=data.get("spdp4h"),
            spdp5m=data.get("spdp5m"),
            sq=data.get("sq", ""),
            st=data.get("st", 0),
            sv=data.get("sv"),
            t=data.get("t"),
            tad2p=data.get("tad2p"),
            tb=data.get("tb", ""),
            tbd=data.get("tbd"),
            tbd2p=data.get("tbd2p"),
            tbdf=data.get("tbdf"),
            tc=data.get("tc"),
            te=data.get("te", ""),
            tfr=data.get("tfr"),
            tfri=data.get("tfri"),
            tfrt=data.get("tfrt"),
            thb=data.get("thb"),
            tla=data.get("tla"),
            tm=data.get("tm", ""),
            tms=data.get("tms"),
            tnd=data.get("tnd"),
            toi=data.get("toi"),
            toich1h=data.get("toich1h"),
            toich24h=data.get("toich24h"),
            toich4h=data.get("toich4h"),
            toivr=data.get("toivr"),
            tp=data.get("tp"),
            tpa=data.get("tpa"),
            tpdp15m=data.get("tpdp15m"),
            tpdp1h=data.get("tpdp1h"),
            tpdp24h=data.get("tpdp24h"),
            tpdp30m=data.get("tpdp30m"),
            tpdp4h=data.get("tpdp4h"),
            tpdp5m=data.get("tpdp5m"),
            tq=data.get("tq", ""),
            tt=data.get("tt", 0),
            tv=data.get("tv"),
        )


@dataclass
class PremiumResponse:
    conversion_base: Optional[str] = None
    currency: Optional[str] = None
    data: List[PremiumView] = field(default_factory=list)
    key: Optional[str] = None
    limit: int = 0
    page: int = 0
    sort: str = ""
    total: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> PremiumResponse:
        return cls(
            conversion_base=data.get("conversion_base"),
            currency=data.get("currency"),
            data=_as_models(PremiumView, data.get("data")),
            key=data.get("key"),
            limit=data.get("limit", 0),
            page=data.get("page", 0),
            sort=data.get("sort", ""),
            total=data.get("total", 0),
        )


@dataclass
class PremiumView:
    detail: Optional[PremiumDetail] = None
    source_annualized_funding_rate: Optional[float] = None
    target_annualized_funding_rate: Optional[float] = None

    @classmethod
    def from_dict(cls, data: dict) -> PremiumView:
        return cls(
            detail=_as_model(PremiumDetail, data.get("detail")),
            source_annualized_funding_rate=data.get("source_annualized_funding_rate"),
            target_annualized_funding_rate=data.get("target_annualized_funding_rate"),
        )


@dataclass
class TelegramChannelsResponse:
    category: Optional[str] = None
    data: List[TelegramChannelsView] = field(default_factory=list)
    key: Optional[str] = None
    limit: int = 0
    page: int = 0
    sort: str = ""
    total: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> TelegramChannelsResponse:
        return cls(
            category=data.get("category"),
            data=_as_models(TelegramChannelsView, data.get("data")),
            key=data.get("key"),
            limit=data.get("limit", 0),
            page=data.get("page", 0),
            sort=data.get("sort", ""),
            total=data.get("total", 0),
        )


@dataclass
class TelegramChannelsView:
    # specifies the channel category
    category: str = ""
    # specifies the channel name
    channel_name: str = ""
    # specifies the channel title
    channel_title: str = ""
    # specifies the creation time of the channel
    created_at: Optional[int] = None
    # specifies the channel description
    description: str = ""
    # specifies the channel link
    link: str = ""
    # specifies the number of subscribers
    subscribers: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> TelegramChannelsView:
        return cls(
            category=data.get("category", ""),
            channel_name=data.get("channelName", ""),
            channel_title=data.get("channelTitle", ""),
            created_at=data.get("createdAt"),
            description=data.get("description", ""),
            link=data.get("link", ""),
            subscribers=data.get("subscribers", 0),
        )


@dataclass
class TelegramMessagesResponse:
    category: Optional[str] = None
    # specifies an array of the Telegram messages
    data: List[TelegramMessagesView] = field(default_factory=list)
    key: Optional[str] = None
    limit: int = 0
    page: int = 0
    sort: str = ""
    total: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> TelegramMessagesResponse:
        return cls(
            category=data.get("category"),
            data=_as_models(TelegramMessagesView, data.get("data")),
            key=data.get("key"),
            limit=data.get("limit", 0),
            page=data.get("page", 0),
            sort=data.get("sort", ""),
            total=data.get("total", 0),
        )


@dataclass
class TelegramMessagesView:
    # specifies the channel handle
    channel_handle: str = ""
    # specifies the channel id
    channel_id: str = ""
    # specifies the channel name
    channel_name: str = ""
    # specifies the number of forwards
    forwards: int = 0
    # specifies the message text
    message: str = ""
    # specifies the message id
    message_id: str = ""
    # specifies the link to Telegram message
    message_link: str = ""
    # specifies the published date
    published_at: int = 0
    # specifies the number of reactions
    reactions: int = 0
    # specifies the number of views
    views: int = 0

    @classmethod
    def from_dict(cls, data: dict) -> TelegramMessagesView:
        return cls(
            channel_handle=data.get("channelHandle", ""),
            channel_id=data.get("channelId", ""),
            channel_name=data.get("channelName", ""),
            forwards=data.get("forwards", 0),
            message=data.get("message", ""),
            message_id=data.get("messageId", ""),
            message_link=data.get("messageLink", ""),
            published_at=data.get("publishedAt", 0),
            reactions=data.get("reactions", 0),
            views=data.get("views", 0),
        )


@dataclass
class TickerResponse:
    currency: str = ""
    data: Optional[TickerView] = None
    market: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> TickerResponse:
        return cls(
            currency=data.get("currency", ""),
            data=_as_model(TickerView, data.get("data")),
            market=data.get("market", ""),
        )


@dataclass
class TickerView:
    # specifies the base token
    base: str = ""
    # specifies the date and the time in UTC milliseconds
    timestamp: int = 0
    # specifies the exchange name
    exchange: str = ""
    # highest bid from orderbook
    highest_bid: Optional[float] = None
    # lowest ask from orderbook
    lowest_ask: Optional[float] = None
    # lower depth(2%)
    lower_depth: Optional[float] = None
    # specifies the market type
    market: str = ""
    # specifies the latest price
    price: Optional[float] = None
    # specifies the price 24 hours ago
    price_24h: Optional[float] = None
    # specified price change between the latest price and the price 24 hours ago
    price_change: Optional[float] = None
    # specifies the quote token
    quote: str = ""
    # specifies the symbol (base-quote)
    symbol: str = ""
    # upper depth(2%)
    upper_depth: Optional[float] = None
    # specifies the trading volume in the last 24 hours
    volume: Optional[float] = None

    @classmethod
    def from_dict(cls, data: dict) -> TickerView:
        return cls(
            base=data.get("b", ""),
            timestamp=data.get("d", 0),
            exchange=data.get("e", ""),
            highest_bid=data.get("hb"),
            lowest_ask=data.get("la"),
            lower_depth=data.get("ld"),
            market=data.get("m", ""),
            price=data.get("p"),
            price_24h=data.get("p24h"),
            price_change=data.get("pc"),
            quote=data.get("q", ""),
            symbol=data.get("s", ""),
            upper_depth=data.get("ud"),
            volume=data.get("v"),
        )


@dataclass
class TokenDetail:
    # specifies cmc id of the token
    cmc_id: Optional[str] = None
    # specifies the token icon url path
    icon: str = ""
    # specifies the unique id
    id: str = ""
    # specifies the name of token
    name: str = ""
    # specifies the token symbol
    symbol: str = ""

    @classmethod
    def from_dict(cls, data: dict) -> TokenDetail:
        return cls(
            cmc_id=data.get("cmc_id"),
            icon=data.get("icon", ""),
            id=data.get("id", ""),
            name=data.get("name", ""),
            symbol=data.get("symbol", ""),
        )
