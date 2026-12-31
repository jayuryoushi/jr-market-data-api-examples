# Graded market calls: Nasdaq 100, S&P 500 and gold, misses included

1,406 calls made by [JayuRyoushi](https://jayuryoushi.pro/open-record?src=github-data), October 9, 2026 to December 30, 2026, each graded later against what the market did. The list starts on the day this grading began.

| When | Graded after | Up and down calls | Right | Always "up" | Always "down" | Likely true rate (95%) |
|---|---|---|---|---|---|---|
| Market hours | 1 hour | 297 | 58.2% | 49.2% | 50.8% | 53 to 64% |
| Market hours | 4 hours | 210 | 58.6% | 50.0% | 50.0% | 52 to 65% |
| Market hours | close | 168 | 55.4% | 51.2% | 48.8% | 48 to 63% |
| Outside | 1 hour | 328 | 48.2% | 49.1% | 50.9% | 43 to 54% |
| Outside | 4 hours | 356 | 57.3% | 43.8% | 56.2% | 52 to 62% |

During US market hours the calls beat a coin one hour later. Outside them they did not.

## Files

- `jr_calls.csv`: one row per call. `called_at_utc`, `market`, `hours` (cash session or outside), `direction` (up, down, neutral), `conviction` (0 to 100), then `move_pct` and `result` after 1 hour, 4 hours and at the close.
- `jr_risk_index.csv`: risk appetite index, 0 to 100, daily since 2023.
- `jr_financial_conditions.csv`: financial conditions index, daily since 2005. Higher is tighter.

`result` is right, wrong or flat (it hardly moved). A neutral call is right when the move stayed small. Empty means that time fell outside the session.

## Know before you use it

- Under three months of calls, mostly bearish.
- Calls are not independent: the Nasdaq and the S&P 500 move together, and several calls can fall on one day.
- The engine and the grading rules changed along the way. Since November 4, 2026 the main record counts market hours only.
- Not a trading result: no entries, stops, costs or sizes. Not financial advice.

## Questions worth trying

- Does conviction say anything about being right?
- Does the hit rate change with the risk index or with financial conditions?
- How much of it is left once overlapping calls are counted once?

License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit JayuRyoushi and link to https://jayuryoushi.pro/open-record?src=github-data
