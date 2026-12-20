# Funding Rate

Historical and latest funding rates for perpetual futures, and funding rate
gaps between exchanges.

## Usage

<details markdown="1"><summary>Sync</summary>

```python
from datamaxi import Datamaxi

maxi = Datamaxi(api_key="YOUR_API_KEY")

exchanges = maxi.funding_rate.exchanges()
symbols = maxi.funding_rate.symbols(exchange="binance")

history, next_request = maxi.funding_rate.history(
    exchange="binance",
    symbol="BTC-USDT",
    page=1,
    limit=100,
    sort="desc",
)

latest = maxi.funding_rate.latest(exchange="binance", symbol="BTC-USDT")

# Biggest funding rate gaps between exchanges, per token
gaps = maxi.funding_rate.gaps(time_range="now", sort_key="apr", min_venues=3)
```

</details>

<details markdown="1"><summary>Async</summary>

```python
import asyncio
from datamaxi.aio import AsyncDatamaxi


async def main():
    async with AsyncDatamaxi(api_key="YOUR_API_KEY") as client:
        exchanges = await client.funding_rate.exchanges()
        symbols = await client.funding_rate.symbols(exchange="binance")

        history, next_request = await client.funding_rate.history(
            exchange="binance",
            symbol="BTC-USDT",
            page=1,
            limit=100,
            sort="desc",
        )

        latest = await client.funding_rate.latest(exchange="binance", symbol="BTC-USDT")

        gaps = await client.funding_rate.gaps(time_range="-7d", sort_key="gap")


asyncio.run(main())
```

</details>

## Notes

- Pagination returns a `next_request` function for the next page.
- Set `pandas=False` to return the raw dict response.
- `gaps` returns the raw dict (`data`, `page`, `limit`, `total`, ...) with the
  API's camelCase keys. Each row pairs the exchange with the highest rate
  (`shortLeg`) and the lowest (`longLeg`); `gap`, `annualizedEdge` and each
  leg's `rate` are fractions (0.001 = 0.1%). With `time_range="now"` rates are
  per each exchange's own interval (`intervalHours`), so sort by `apr`.

::: datamaxi.resources.FundingRate
    options:
      show_submodules: true
      show_source: false
