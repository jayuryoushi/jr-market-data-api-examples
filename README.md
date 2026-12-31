# JayuRyoushi API examples

Small Python examples for the [JayuRyoushi](https://jayuryoushi.pro/trading-data-api?src=github-example) market data API: a market bias for the Nasdaq 100, S&P 500 and gold, a daily risk appetite index, a daily financial conditions index, a release calendar, and JR's calls with their grades, misses included.

## Start without a key

```
pip install -r requirements.txt
python market_now.py
```

What it printed on December 28, 2026:

```
Nasdaq 100: No clear read, conviction 50 (as of 2026-12-28T23:22 UTC)
S&P 500: No clear read, conviction 50 (as of 2026-12-28T23:02 UTC)
Gold: No clear read, conviction 50 (as of 2026-12-28T23:42 UTC)
Risk appetite: 61.9 of 100, Risk-on (2026-12-28)
Financial conditions: +0.45, Tight (2026-12-23)
```

## The examples

| File | What it does | Key |
|---|---|---|
| `market_now.py` | JR's bias on three markets, and the two indices | None |
| `release_guard.py` | Tells your bot to pause around big economic releases | Free |
| `check_the_record.py` | How JR's calls did over the last 30 days | Free |

For a free key, [open an account](https://app.jayuryoushi.pro/login?register=1&src=github-example) (no card), then gear icon → API. Put it in the environment variable `JR_API_KEY`. Don't write it into your code.

## Addresses that need no key

| Address | Answer |
|---|---|
| `https://app.jayuryoushi.pro/api/public/bias/nq` (also `es`, `gold`) | JR's bias and conviction, at least an hour old |
| `https://app.jayuryoushi.pro/api/public/risk-index` | [Risk appetite](https://jayuryoushi.pro/risk-index?src=github-example), 0 to 100. Add `?history=1` for every day |
| `https://app.jayuryoushi.pro/api/public/fci` | [Financial conditions](https://jayuryoushi.pro/financial-conditions?src=github-example), daily since 2005. Add `?history=1` for every day |

Please stay under 60 requests a minute.

## Good to know

- The API sends views and measurements. It has no entries, stops or sizes, and nothing here is financial advice.
- It has no market prices. Bring your own feed for those.
- The free plan is 1,000 calls a day. Pro, at $39 a month, adds the current view with its reasons, dealer levels, options, FX and crypto.
- The values of the two indices are licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): credit JayuRyoushi. The code here is MIT.

[Documentation](https://jayuryoushi.pro/api-docs?src=github-example) · [The public scorecard](https://jayuryoushi.pro/scorecard?src=github-example)

## Open data

[`open-record/`](open-record/): every graded JR market call since October 2026, misses included, as CSV files (CC BY 4.0; the code in this repository keeps its own license).
