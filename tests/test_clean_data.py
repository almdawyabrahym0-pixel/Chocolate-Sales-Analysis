import pandas as pd
import pytest

from Python.clean_data import clean_sales


def test_does_not_impute_missing_revenue(tmp_path):
    source = pd.DataFrame({
        "Order_ID": ["A", "B"],
        "Product": ["Dark", "Milk"],
        "Country": ["AU", "AU"],
        "Channel": ["Retail", "Online"],
        "Salesperson": ["Sam", "Lee"],
        "Order_Date": ["2024-01-01", "2024-01-02"],
        "Discount_Pct": [5, 6],
        "Price_per_Box": [10, 12],
        "Marketing_Spend": [2, 3],
        "Boxes_Shipped": [1, 2],
        "Amount": ["100", None],
    })
    path = tmp_path / "sales.csv"
    source.to_csv(path, index=False)

    cleaned, report = clean_sales(path)

    assert len(cleaned) == 1
    assert cleaned["Amount"].sum() == 100
    assert report["rows_missing_amount"] == 1
    assert report["revenue_imputation"] == "none"


def test_removes_exact_duplicates_and_flags_negative_boxes(tmp_path):
    row = {
        "Order_ID": "A", "Product": "Dark", "Country": "AU",
        "Channel": "Retail", "Salesperson": "Sam", "Order_Date": "2024-01-01",
        "Discount_Pct": 5, "Price_per_Box": 10, "Marketing_Spend": 2,
        "Boxes_Shipped": -2, "Amount": 100,
    }
    path = tmp_path / "sales.csv"
    pd.DataFrame([row, row]).to_csv(path, index=False)

    cleaned, report = clean_sales(path)

    assert len(cleaned) == 1
    assert bool(cleaned.iloc[0]["Quality_Flag_Negative_Boxes"]) is True
    assert report["exact_duplicate_rows_removed"] == 1
    assert report["analysis_rows_with_negative_boxes"] == 1


def test_rejects_missing_required_columns(tmp_path):
    path = tmp_path / "sales.csv"
    pd.DataFrame({"Order_ID": ["A"]}).to_csv(path, index=False)

    with pytest.raises(ValueError, match="Missing required columns"):
        clean_sales(path)


def test_parses_mixed_date_formats(tmp_path):
    source = pd.DataFrame({
        "Order_ID": ["A", "B", "C"],
        "Product": ["Dark", "Milk", "White"],
        "Country": ["AU", "AU", "JP"],
        "Channel": ["Retail", "Online", "Wholesale"],
        "Salesperson": ["Sam", "Lee", "Kai"],
        "Order_Date": ["2023-08-13", "12-03-2023", "04 Apr 2022"],
        "Discount_Pct": [5, 6, 7],
        "Price_per_Box": [10, 12, 9],
        "Marketing_Spend": [2, 3, 1],
        "Boxes_Shipped": [1, 2, 3],
        "Amount": [100, 200, 300],
    })
    path = tmp_path / "mixed_dates.csv"
    source.to_csv(path, index=False)

    cleaned, report = clean_sales(path)

    assert len(cleaned) == 3
    assert cleaned["Order_Date"].notna().all()
    assert report["rows_missing_order_date"] == 0
    assert set(cleaned["Order_Date"].dt.year) == {2022, 2023}
