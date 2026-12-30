# Runbook: from nothing to the dashboard

Every command below is written to run from a fresh clone on Windows, macOS or Linux. Where a step
needs the full dataset, it says so.

## 1. Prerequisites

- Python 3.10 or newer.
- Microsoft SQL Server only for the SQL half; the Python pipeline and the tests need nothing else.

## 2. Get the code

```bash
git clone https://github.com/almdawyabrahym0-pixel/Chocolate-Sales-Analysis.git
cd Chocolate-Sales-Analysis
```

## 3. Python environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

## 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 5. Get the data

Nothing to download: `Data/Chocolate_Sales.csv` is in the repository. Put a replacement export in the same place and the pipeline runs unchanged.

## 6. Run the pipeline

```bash
python Python/clean_data.py --input Data/Chocolate_Sales.csv --output-dir outputs
python -m pytest -q
```

## 7. Load the model (SQL Server, optional)

Create a database, import the cleaned CSV from `outputs/` into a table named `chocolate_sales_table`, then run `SQL/Query_chocolate_sales.sql` in SQL Server Management Studio.

## 8. Rebuild the dashboard page

```bash
No build step: `index.html` is a static page with its aggregates embedded.
```

## 9. Open it

- Static page: open `index.html`, or the [published version](https://almdawyabrahym0-pixel.github.io/Chocolate-Sales-Analysis/).
- Power BI: open `Dashboard/Chocolate_dashboard.pbix` in Power BI Desktop.

## Troubleshooting

- **`Amount` will not parse as a number.** 2,750 values carry a `$`; strip it before casting, as `Python/clean_data.py` does.
- **Dates land in the wrong order.** The file mixes formats; confirm the source locale before reading day/month.
- **`pytest` cannot import the module.** Run it from the repository root.
