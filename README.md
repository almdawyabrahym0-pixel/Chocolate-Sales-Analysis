# Chocolate Sales Analysis — Business Case Study

An end-to-end sales analytics project built with Python, SQL Server, Excel and Power BI. The repository currently contains a 200,000-row sales file, a cleaning notebook, SQL analysis, a Power BI report and a published web dashboard.

> **Data integrity note:** The repository does not yet document a verifiable original dataset publisher or business owner. Treat the records as an analytical dataset, not audited company results, until provenance is confirmed. No profit or ROI claim is made because product cost and contribution-margin fields are not documented.

## Executive summary

This project explores how sales vary across products, countries, sales channels and salespeople. It is designed to answer practical commercial questions:

- Which products and markets contribute most to recorded sales?
- How is recorded revenue distributed across channels?
- How does revenue change over time?
- Which salespeople lead on recorded revenue?
- Where do data-quality issues affect the reliability of reporting?

## Business problem

A sales team needs a consistent view of commercial performance. Raw order exports can contain missing dates, inconsistent numeric formats, duplicate records and implausible quantities. If these issues are not handled transparently, dashboards may report misleading revenue, order and volume metrics.

## Analytical approach

1. **Profile the source data** — inspect schema, missingness, duplicate records, date coverage and numeric ranges.
2. **Clean transparently** — standardise text, parse dates and numeric fields, remove exact duplicate rows, and preserve questionable records for explicit review.
3. **Validate metrics** — distinguish revenue from profit; reconcile row counts and totals between Python, SQL and Power BI.
4. **Analyse performance** — compare products, countries, channels, time periods and salespeople.
5. **Communicate findings** — present a dashboard and recommendations only where the underlying data supports them.

## Current repository assets

| Asset | Purpose |
|---|---|
| `Data/Chocolate_Sales.csv` | Raw source file |
| `Data/Cleaned_Chocolate_Sales.xlsx` | Existing cleaned workbook (legacy output; regenerate with the documented pipeline before relying on it) |
| `Python/Python_script.ipynb` | Original exploratory notebook |
| `Python/clean_data.py` | Reproducible cleaning and quality-report pipeline |
| `SQL/Query_chocolate_sales.sql` | SQL analysis queries |
| `Dashboard/Chocolate_dashboard.pbix` | Power BI report |
| `Dashboard/Screenshot/Dashboard_overview.png` | Dashboard preview |
| `index.html` | Published interactive web dashboard |
| `tests/` | Automated data-cleaning tests |

## Dashboard

- **[Open the interactive dashboard](https://almdawyabrahym0-pixel.github.io/Chocolate-Sales-Analysis/)**
- [View the dashboard screenshot](Dashboard/Screenshot/Dashboard_overview.png)
- [Open the Power BI report file](Dashboard/Chocolate_dashboard.pbix)

The Power BI file requires Power BI Desktop. The web dashboard is a separate published view; its figures should be reconciled with the cleaned dataset before being used for business decisions.

## Verified source-file checks (current repository CSV)

A direct scan of the 200,000-row CSV confirms: 437 blank order dates; no duplicate Order_ID values; no exact duplicate rows; 1,956 negative Boxes_Shipped values; no negative Amount values; and no nonpositive Price_per_Box values. The 199,563 rows with dates sum to **102,337,823.64** in recorded Amount. The entire raw file, including the 437 undated rows, sums to **102,572,394.94**. The difference is the recorded Amount on rows without a date. The dashboard's embedded country, product, monthly and salesperson aggregates reconcile to 102,337,823.64.

The source uses mixed date representations (ISO, slash-separated, hyphen-separated and abbreviated-month formats). The cleaning pipeline now uses Pandas mixed-format parsing to preserve parseable dates. Ambiguous day/month strings still require confirmation of the source's locale convention before interpreting daily trends.

## Data quality and metric definitions

- **Revenue / Sales:** sum of the recorded `Amount` field. This is not profit.
- **Orders:** count of non-null `Order_ID` values; confirm whether each row represents one order before interpreting this as unique orders.
- **Boxes shipped:** sum of `Boxes_Shipped`. Negative values are flagged for investigation because they may represent returns or data errors.
- **Average order value:** revenue divided by the count of valid order IDs, after confirming the row/order grain.
- **Profit / ROI:** not calculated. Cost of goods sold, operating costs and a documented profit definition are not currently available.

Missing `Amount` values are not median-imputed in the new pipeline because doing so invents revenue. Missing values in other columns are reported per column in the JSON quality report. Missing descriptive numeric fields are not imputed by this pipeline; their missingness remains visible in the cleaned file and quality report. Rows with negative shipped quantities are retained and flagged rather than silently deleted. The raw file contains 1,956 such rows; their recorded Amount values are positive, so they cannot safely be classified as returns without transaction-level business definitions.

## Reproducible setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python Python/clean_data.py --input Data/Chocolate_Sales.csv --output-dir outputs
python -m pytest
```

The pipeline writes a cleaned CSV and a JSON quality report to `outputs/`. It does not overwrite the original source file.

## SQL Server

1. Create or select a database.
2. Import the cleaned CSV generated by the Python pipeline into a table named `chocolate_sales_table`.
3. Open `SQL/Query_chocolate_sales.sql` in SQL Server Management Studio.
4. Run the analysis queries after confirming the table and column types.

The SQL script is written for SQL Server (T-SQL). Adjust the import/table setup for your own environment.

## Limitations and next steps

- Confirm and cite the original dataset source, license and collection context.
- Reconcile the published HTML dashboard and Power BI report against the same cleaned dataset.
- Investigate negative quantities and confirm whether they represent returns.
- Confirm whether `Order_ID` is unique and whether each row is an order line or a complete order.
- Add documented currency, timezone, tax and discount definitions.
- Add cost data before attempting profit, margin or ROI analysis.

## Author

**Ibrahim Al-Maadawi** — Data Analyst

[GitHub profile](https://github.com/almdawyabrahym0-pixel) · [Portfolio](https://almdawyabrahym0-pixel.github.io/Portfolio/)

## Architecture

<p align="center">
  <img src="docs/ARCHITECTURE.svg" alt="Chocolate sales architecture: 200,000-row CSV, Python cleaning pipeline, JSON quality report, SQL Server table, Power BI report and static page" width="100%" />
</p>

One raw CSV is cleaned once, the cleaned file and a JSON quality report are written to `outputs/`, and every report afterwards - SQL, Power BI, the web page - is meant to be reconciled against that same cleaned file rather than against the raw export.

## Dashboard

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Chocolate-Sales-Analysis/"><img src="Dashboard/Screens/web_overview.png" alt="Chocolate sales dashboard, live page: revenue, orders, boxes and average order value with revenue by country and product" width="100%" /></a>
</p>
<p align="center">
  <img src="Dashboard/Screens/web_detail.png" alt="Chocolate sales dashboard, live page: monthly revenue, top salespeople and revenue by channel" width="100%" />
</p>
<p align="center"><sub>Screenshots captured from the live page on 30 December 2026, 2400 px wide.</sub></p>

## Running it from zero

```bash
pip install -r requirements.txt
python Python/clean_data.py --input Data/Chocolate_Sales.csv --output-dir outputs
python -m pytest -q
```

The full walkthrough, including the data step and the SQL Server load, is in
[`docs/RUNBOOK.md`](docs/RUNBOOK.md).

## Documentation

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) - where the data comes from, its period, size and licence.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) - every check run against the files, with its result.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md) - setup, data, pipeline, SQL load and dashboard rebuild.


