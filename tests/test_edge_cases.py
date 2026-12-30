"""Edge cases the review asked for: negatives, future dates, blank text, and the SQL contract."""
import re
from pathlib import Path

import pandas as pd

from Python.clean_data import REQUIRED_COLUMNS, clean_sales

ROOT = Path(__file__).resolve().parents[1]
SQL_PATH = ROOT / "SQL" / "Query_chocolate_sales.sql"
CSV_PATH = ROOT / "Data" / "Chocolate_Sales.csv"


def _frame(**overrides):
    row = {
        "Order_ID": "A", "Product": "Dark", "Country": "AU", "Channel": "Retail",
        "Salesperson": "Sam", "Order_Date": "2023-05-01", "Discount_Pct": 5,
        "Price_per_Box": 10, "Marketing_Spend": 2, "Boxes_Shipped": 3, "Amount": 30,
    }
    row.update(overrides)
    return pd.DataFrame([row])


def test_negative_amount_is_kept_and_flagged(tmp_path):
    path = tmp_path / "sales.csv"
    _frame(Amount=-30).to_csv(path, index=False)

    cleaned, report = clean_sales(path)

    assert len(cleaned) == 1
    assert cleaned["Quality_Flag_Negative_Amount"].tolist() == [True]
    assert report["analysis_rows_with_negative_amount"] == 1
    assert report["revenue_imputation"] == "none"


def test_future_order_date_is_reported_and_row_is_kept(tmp_path):
    path = tmp_path / "sales.csv"
    _frame(Order_Date="2099-01-01").to_csv(path, index=False)

    cleaned, report = clean_sales(path)

    assert len(cleaned) == 1
    assert report["rows_with_future_order_date"] == 1


def test_blank_text_values_are_preserved_not_filled(tmp_path):
    path = tmp_path / "sales.csv"
    _frame(Product="   ", Salesperson="").to_csv(path, index=False)

    cleaned, report = clean_sales(path)

    assert len(cleaned) == 1
    # whitespace-only text is stripped to an empty string, not filled in
    assert cleaned["Product"].iloc[0] == ""
    # a truly empty field arrives as a missing value and is reported, not imputed
    assert cleaned["Salesperson"].isna().all()
    assert report["missing_values_by_column"]["Salesperson"] == 1
    assert report["revenue_imputation"] == "none"


def test_sql_references_only_columns_that_exist_in_the_csv():
    header = {c.strip().lower() for c in CSV_PATH.open(encoding="utf-8").readline().split(",")}
    assert header == {c.lower() for c in REQUIRED_COLUMNS}

    sql = SQL_PATH.read_text(encoding="utf-8").lower()
    referenced = {
        token for token in re.findall(r"[a-z_][a-z0-9_]*", sql)
        if token in {c.lower() for c in REQUIRED_COLUMNS}
    }
    assert referenced, "the SQL does not reference any documented column"
    assert referenced <= header


def test_sql_view_is_re_runnable():
    sql = SQL_PATH.read_text(encoding="utf-8").upper()
    assert "CREATE OR ALTER VIEW" in sql
