# Data quality checks

**Run of record:** a fresh run on 30 December 2026 against `Data/Chocolate_Sales.csv` (200,000 rows), plus the pytest suite that runs in CI.

**Method:** pandas read of the raw CSV with `Amount` parsed from text, then duplicate, missing, range and total checks.

| # | Check | What it tests | Result |
|---:|---|---|---|
| 1 | Row count | rows in the raw file | 200,000 |
| 2 | Duplicate rows | exact duplicate rows | 0 |
| 3 | Order_ID uniqueness | `Order_ID` repeated | 0 duplicates |
| 4 | Missing cells | nulls per column | 1,844 cells: Order_Date 437, Discount_Pct 489, Price_per_Box 457, Marketing_Spend 461 |
| 5 | Amount as text | values that are not plain numbers | 2,750 values carry a `$` sign; all 200,000 parse once it is stripped |
| 6 | Negative quantities | `Boxes_Shipped` below zero | 1,956 rows, kept and flagged |
| 7 | Negative amounts | `Amount` below zero | 0 |
| 8 | Non-positive price | `Price_per_Box` at or below zero | 0 |
| 9 | Total recorded | sum of `Amount` over the whole file | 102,572,394.94 |
| 10 | Total dated | sum of `Amount` where the order has a date | 102,337,823.64, the figure the dashboard reconciles to |
| 11 | Date coverage | order dates parseable | 1 January 2022 to 31 December 2023, 437 rows undated |
| 12 | CI tests | cleaning and SQL contract tests | `tests/test_clean_data.py` and `tests/test_sql_contract.py` run on every push; 13 tests pass |
| 13 | Edge cases | negative amounts, future dates, blank text, SQL column names against the CSV header | added in `tests/test_edge_cases.py`: negative amount kept and flagged, future date counted, blank text reported not filled, SQL references only documented columns |

| 14 | `Amount` reconciliation | `Price_per_Box x Boxes_Shipped x (1 - Discount_Pct/100)` against the recorded `Amount` | 8,321 of 200,000 rows agree within $1 (4.2%); correlation 0.88. `Amount` is used as reported and is not derivable from the price, quantity and discount columns. |

## What these checks mean

Missing amounts are never imputed, because imputing revenue invents money. Rows with negative quantities stay in the file and are reported, and the two totals above exist so anyone can see exactly how much recorded value sits outside the dated series.

## What is not checked

- No source or licence, so the data cannot be cited.
- Currency, tax, discount and timezone definitions are not documented in the file.
- No cost of goods, so profit, margin and ROI are not calculated at all.
