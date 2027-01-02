<div align="center">
  <img src="assets/hero.svg" alt="Chocolate Sales Analysis: 200,000 order rows, 102.3 million dollars of recorded revenue across five countries, January 2022 to December 2023" width="100%" />
</div>

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.0%2B-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL_Server-T--SQL-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-report-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![License](https://img.shields.io/badge/License-MIT-3DA639?style=for-the-badge)

![Rows](https://img.shields.io/badge/order_rows-200%2C000-ff8a3d?style=for-the-badge)
![Revenue](https://img.shields.io/badge/recorded_revenue-%24102.3M-ff8a3d?style=for-the-badge)
![Period](https://img.shields.io/badge/period-2022--2023-ff8a3d?style=for-the-badge)
![Markets](https://img.shields.io/badge/markets-5_countries-ff8a3d?style=for-the-badge)

</div>

<p align="center">
  A sales dataset of 200,000 order rows, cleaned in Python, queried in SQL Server, modelled in Power BI
  and published as a live web dashboard. Every number below is computed from the file in <code>Data/</code>.
</p>

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Chocolate-Sales-Analysis/"><b>Live dashboard</b></a>
  &nbsp;·&nbsp;
  <a href="docs/DATA_SOURCE.md">Data source</a>
  &nbsp;·&nbsp;
  <a href="docs/DATA_QUALITY_CHECKS.md">Data quality checks</a>
  &nbsp;·&nbsp;
  <a href="docs/RUNBOOK.md">Runbook</a>
</p>

## Contents

| | |
|---|---|
| [The numbers at a glance](#the-numbers-at-a-glance) | The whole dataset in one table |
| [What the data says](#what-the-data-says) | Six findings, each with a chart |
| [The dashboard](#the-dashboard) | Live page and Power BI report |
| [How it works](#how-it-works) | Pipeline, files, quickstart |
| [Data quality](#data-quality) | What is broken in the raw file |
| [What this does not claim](#what-this-does-not-claim) | Provenance and limits |

## The numbers at a glance

| Metric | Value |
|---|---|
| Recorded revenue, dated rows | **$102,337,823.64** |
| Rows | **200,000** (199,563 with a parseable date) |
| Period | 1 January 2022 to 31 December 2023 |
| Grain | One order line per row, `Order_ID` unique, 0 duplicate rows |
| Markets | 5 countries · 12 products · 3 channels · 25 salespeople |
| Average per row | **$512.81** |
| Boxes shipped | 27,852,110 |
| Average discount | 13.1% |
| Marketing spend | $19,009,477.80 (**18.6%** of recorded revenue) |
| 2023 vs 2022 | **+4.7%** ($49.99M → $52.35M) |

> Revenue here means the recorded `Amount` field. It is not profit. The file has no cost of goods, operating cost or margin field, so no profit or ROI figure appears anywhere in this repository.

## What the data says

### 1. Two markets carry 77% of revenue, and Brazil earns more per order

<p align="center">
  <img src="assets/revenue-by-country.png" alt="Bar chart of recorded revenue by country: Australia 42.3M, Brazil 36.5M, Germany 11.3M, India 6.5M, Japan 5.6M" width="100%" />
</p>

Australia ($42.33M, 41.4%) and Brazil ($36.55M, 35.7%) together hold 77.1% of recorded revenue. Germany is a distant third at $11.33M (11.1%), then India at $6.48M (6.3%) and Japan at $5.65M (5.5%).

Australia gets there on volume: 46.3% of all rows are Australian. Brazil ships a quarter of the rows (26.5%) but earns almost as much, because the average Brazilian row is worth **$691.65** against **$458.21** for Australia, 51% more per order.

<p align="center">
  <img src="assets/revenue-per-row.png" alt="Bar chart of average recorded amount per order row by country: Brazil 692, Japan 486, Australia 458, Germany 449, India 371" width="100%" />
</p>

<sub>Average recorded amount per row: Brazil $691.65, Japan $485.51, Australia $458.21, Germany $449.34, India $370.56. India is the weakest market on both counts: fewest rows of the big three and the lowest value per order.</sub>

### 2. Three products are 63.7% of the business

<p align="center">
  <img src="assets/revenue-by-product.png" alt="Bar chart of recorded revenue by product, led by 70% Dark Bar at 26.3M, Mixed Assortment Box at 19.5M and Truffle Gift Box at 19.4M" width="100%" />
</p>

| Product | Recorded revenue | Share |
|---|---:|---:|
| 70% Dark Bar | $26,311,208.87 | 25.7% |
| Mixed Assortment Box | $19,485,568.10 | 19.0% |
| Truffle Gift Box | $19,358,724.31 | 18.9% |
| Milk Classic Bar | $6,237,124.16 | 6.1% |
| Almond Crunch Bar | $5,773,121.16 | 5.6% |

The top three are 63.7% of revenue and the top five are 75.4%. The other seven products share the remaining 24.6%, with Hazelnut Milk Bar lowest at $2.16M (2.1%). A sales plan built on this file is a plan about one dark bar and two gift boxes.

### 3. Retail and wholesale are 89% of revenue, and every channel grew at the same rate

<p align="center">
  <img src="assets/channel-split.png" alt="Donut chart of revenue by channel: Retail 52.4%, Wholesale 36.6%, Online 11.0%" width="100%" />
</p>

| Channel | Recorded revenue | Rows | Share | 2023 vs 2022 |
|---|---:|---:|---:|---:|
| Retail | $53,662,210.59 | 116,241 | 52.4% | +5.0% |
| Wholesale | $37,407,371.97 | 59,125 | 36.6% | +4.5% |
| Online | $11,268,241.08 | 24,197 | 11.0% | +4.1% |

The 2023 gain of 4.7% is spread almost evenly across all three channels. That points to volume growth in the existing mix rather than a shift toward online.

### 4. Q4 is the quarter, and December is the peak

<p align="center">
  <img src="assets/monthly-revenue.png" alt="Line chart of recorded revenue for each month from January 2022 to December 2023, peaking at 5.65M in December 2023 and lowest at 3.58M in June 2022" width="100%" />
</p>

| Quarter | Share of revenue |
|---|---:|
| Q4 | **29.0%** |
| Q1 | 25.2% |
| Q3 | 23.3% |
| Q2 | 22.5% |

The best month is December 2023 at $5,652,762.70 and the weakest is June 2022 at $3,580,185.54, a 1.58x gap. Across 24 months the series stays in a narrow band, which is what you would expect from a stable order book with a seasonal lift at the end of the year.

### 5. The sales leaderboard measures volume, not deal size

<p align="center">
  <img src="assets/top-salespeople.png" alt="Bar chart of recorded revenue by salesperson, led by Arjun Mehta at 34.6M" width="100%" />
</p>

| Salesperson | Recorded revenue | Rows | Per row |
|---|---:|---:|---:|
| Arjun Mehta | $34,616,018.59 | 67,437 | $513.31 |
| Priya Sharma | $14,991,455.49 | 29,264 | $512.28 |
| Emily Clarke | $9,101,838.36 | 17,751 | $512.75 |
| Lucas Walker | $6,362,312.42 | 12,493 | $509.27 |
| Rohan Patel | $4,926,871.27 | 9,742 | $505.74 |

The top five of 25 salespeople are 68.4% of revenue, and Arjun Mehta alone is 33.8% of it. The interesting part is the last column: every top performer lands between $505.74 and $513.31 per row. The ranking is decided by how many rows a person handles, not by the size of their deals.

### 6. Marketing and discounting are large enough to matter, and margin cannot be tested

Marketing spend of $19,009,477.80 is 18.6% of recorded revenue, and the average discount is 13.1%. Both are big enough that margin would decide whether this book is healthy. It cannot be tested here: the file has no unit cost, shipping cost or margin field, so this project reports revenue and stops there.

## The dashboard

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Chocolate-Sales-Analysis/"><img src="Dashboard/Screens/web_overview.png" alt="Chocolate sales dashboard, live page: revenue, orders, boxes and average order value with revenue by country and product" width="100%" /></a>
</p>
<p align="center">
  <img src="Dashboard/Screens/web_detail.png" alt="Chocolate sales dashboard, live page: monthly revenue, top salespeople and revenue by channel" width="100%" />
</p>
<p align="center"><sub>The published page, and the Power BI report in <code>Dashboard/Chocolate_dashboard.pbix</code>. Its country, product, monthly and salesperson totals reconcile to $102,337,823.64.</sub></p>

## How it works

<p align="center">
  <img src="docs/ARCHITECTURE.svg" alt="Pipeline diagram: raw CSV, Python cleaning, JSON quality report, SQL Server table, Power BI report, static page" width="100%" />
</p>

One raw CSV is cleaned once, a cleaned file and a JSON quality report are written, and every report afterwards is reconciled against that same cleaned file rather than against the raw export.

Nothing is imputed. A row with no `Order_Date` or no `Amount` is excluded and counted; every other missing value stays missing in the cleaned file (`Discount_Pct` 451, `Price_per_Box` 424, `Marketing_Spend` 421 cells). The quality flags are `pd.NA` where the value they judge is unknown, because unknown is not invalid. `Python/Python_script.ipynb` runs the same function, so the notebook and the script cannot report different numbers.

```bash
pip install -r requirements.txt
python Python/clean_data.py --input Data/Chocolate_Sales.csv --output-dir outputs
python -m pytest -q
```

| Path | What it is |
|---|---|
| `Data/Chocolate_Sales.csv` | Raw source file, 200,000 rows, 11 columns |
| `Data/Cleaned_Chocolate_Sales.xlsx` | The analysis frame the notebook writes: 199,563 dated rows, no imputed cells |
| `Python/clean_data.py` | Reproducible cleaning and quality-report pipeline |
| `Python/Python_script.ipynb` | The same pipeline as a walkthrough: it calls `clean_sales()`, so it cannot drift from the script |
| `SQL/Query_chocolate_sales.sql` | T-SQL analysis queries |
| `Dashboard/Chocolate_dashboard.pbix` | Power BI report |
| `index.html` | Published web dashboard |
| `assets/` | Charts in this README, built from the CSV |
| `tests/` | Cleaning, edge-case and SQL contract tests |
| `docs/` | Data source, quality checks, runbook, architecture |

The SQL script is written for SQL Server (T-SQL). Import the cleaned CSV into a table named `chocolate_sales_table`, then run the queries in `SQL/Query_chocolate_sales.sql`. The full walkthrough is in [`docs/RUNBOOK.md`](docs/RUNBOOK.md).

### Stack

| Layer | Tool |
|---|---|
| Cleaning and metrics | Python 3.10+, pandas 2.0+ |
| Tests | pytest, run on every push by `.github/workflows/tests.yml` |
| Analysis queries | SQL Server (T-SQL) |
| Reporting | Power BI (`.pbix`), static HTML page |
| Charts in this README | matplotlib, dark theme, built from the raw CSV |

## Data quality

The raw file is usable but not clean. A direct scan of all 200,000 rows:

| Check | Result |
|---|---|
| Blank `Order_Date` | 437 rows, holding $234,571.30 of recorded Amount |
| Exact duplicate rows | 0 |
| Duplicate `Order_ID` | 0 |
| Null cells | 1,844 across four columns: `Order_Date` 437, `Discount_Pct` 489, `Price_per_Box` 457, `Marketing_Spend` 461 |
| Amounts stored as text | 2,750 values carry a `$`; all 200,000 parse once it is stripped |
| Negative `Boxes_Shipped` | 1,956 rows in the file (1,950 dated), kept and flagged |
| Negative `Amount` | 0 |
| Non-positive `Price_per_Box` | 0 |
| Mixed date formats | ISO, slash, hyphen and abbreviated-month strings, parsed with pandas mixed-format parsing |

Missing values are never imputed. Median-imputing an `Amount` would invent revenue. Rows with negative box counts are retained and flagged rather than deleted, because their `Amount` is positive and they cannot be classified as returns without a transaction-level business definition. Every check, with its method and what it does not cover, is in [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md).

## What this does not claim

- **Provenance is not recorded.** The repository does not document a verifiable publisher, owner or licence for the data. A public Kaggle file with the same name holds 3,282 rows, so it is not the source of this 200,000-row file. The origin stays unconfirmed, and the records should be read as an analytical dataset, not audited company results. The code is MIT licensed (`LICENSE`).
- **Revenue is not profit.** No cost, tax or margin field exists, so no profit, margin or ROI number is produced here.
- **Currency is not stated.** Amounts are reported as they appear in the file, without a currency label.
- **`Amount` does not reconcile with the price fields.** `Price_per_Box x Boxes_Shipped x (1 - Discount_Pct/100)` matches the recorded `Amount` within $1 on only 8,321 of the 200,000 raw rows (8,309 of the 199,563 dated rows; 4.2% either way); the two are correlated (r = 0.88) but not equal. Every revenue figure here is the recorded `Amount`, and it cannot be recomputed from the transaction fields. Treat `Amount` as the reported value and the other columns as separate attributes, not as a formula.
- **Row grain is assumed.** Each row is treated as one order line because `Order_ID` is unique. Whether a row is a line or a whole order is not documented by the source.
- **Daily trends are unreliable.** Ambiguous day/month strings need the source's locale convention confirmed before any day-level reading.
- **Open work:** confirm the dataset source and licence, reconcile the Power BI and HTML reports to the same cleaned file, and establish whether negative quantities are returns.

## Documentation

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md): where the data comes from, its period, size and licence status.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md): every check run against the files, with its result.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md): setup, data, pipeline, SQL load and dashboard rebuild.
- [`docs/ARCHITECTURE.svg`](docs/ARCHITECTURE.svg): the pipeline diagram used above.

## Credits

**Ibrahim Al-Maadawi**, data analyst.

[GitHub](https://github.com/almdawyabrahym0-pixel) · [Portfolio](https://almdawyabrahym0-pixel.github.io/Portfolio/) · [Live dashboard](https://almdawyabrahym0-pixel.github.io/Chocolate-Sales-Analysis/)

<sub>Charts and figures in this README were computed from <code>Data/Chocolate_Sales.csv</code> on 2 January 2027. Re-run the pipeline and the numbers move with the data.</sub>
