"""Reproducible, conservative cleaning pipeline for Chocolate Sales.

The source is treated as order-level only after the analyst verifies its grain.
No revenue is imputed. Suspicious quantities are flagged, not silently removed.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = {
    "Order_ID", "Product", "Country", "Channel", "Salesperson",
    "Order_Date", "Discount_Pct", "Price_per_Box",
    "Marketing_Spend", "Boxes_Shipped", "Amount",
}
TEXT_COLUMNS = ["Product", "Country", "Channel", "Salesperson"]
NUMERIC_COLUMNS = ["Discount_Pct", "Price_per_Box", "Marketing_Spend", "Boxes_Shipped", "Amount"]


def clean_sales(input_path: str | Path) -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(input_path)
    missing_columns = sorted(REQUIRED_COLUMNS - set(df.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    source_rows = len(df)
    df = df.copy()
    exact_duplicates = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()

    for column in TEXT_COLUMNS:
        df[column] = df[column].astype("string").str.strip()

    for column in NUMERIC_COLUMNS:
        # Handles values such as "$1,234.50" without guessing locale.
        cleaned = df[column].astype("string").str.replace(r"[$,]", "", regex=True).str.strip()
        df[column] = pd.to_numeric(cleaned, errors="coerce")

    df["Order_Date"] = pd.to_datetime(df["Order_Date"], format="mixed", errors="coerce")
    missing_dates = int(df["Order_Date"].isna().sum())
    missing_values_by_column = {column: int(df[column].isna().sum()) for column in df.columns}
    future_dates = int((df["Order_Date"] > pd.Timestamp.now().normalize()).sum())
    missing_amount = int(df["Amount"].isna().sum())
    missing_order_id = int(df["Order_ID"].isna().sum())
    duplicate_order_ids = int(df["Order_ID"].duplicated(keep=False).sum())

    # Do not invent revenue. Exclude rows with no date or amount from the
    # analysis-ready file, but disclose their counts in the quality report.
    analysis = df.loc[df["Order_Date"].notna() & df["Amount"].notna()].copy()

    negative_boxes = int((analysis["Boxes_Shipped"] < 0).sum())
    zero_or_negative_price = int((analysis["Price_per_Box"] <= 0).sum())
    invalid_discount = int(((analysis["Discount_Pct"] < 0) | (analysis["Discount_Pct"] > 100)).sum())
    negative_amount = int((analysis["Amount"] < 0).sum())

    # Keep suspect transactions visible; flags support review instead of
    # silently treating returns/adjustments as ordinary shipments.
    analysis["Quality_Flag_Negative_Boxes"] = analysis["Boxes_Shipped"] < 0
    analysis["Quality_Flag_Negative_Amount"] = analysis["Amount"] < 0
    analysis["Quality_Flag_Invalid_Discount"] = (
        (analysis["Discount_Pct"] < 0) | (analysis["Discount_Pct"] > 100)
    )
    analysis["Quality_Flag_Invalid_Price"] = analysis["Price_per_Box"] <= 0

    quality = {
        "source_rows": source_rows,
        "rows_after_exact_duplicate_removal": len(df),
        "analysis_ready_rows": len(analysis),
        "exact_duplicate_rows_removed": exact_duplicates,
        "rows_missing_order_date": missing_dates,
        "rows_missing_amount": missing_amount,
        "rows_missing_order_id": missing_order_id,
        "missing_values_by_column": missing_values_by_column,
        "rows_with_future_order_date": future_dates,
        "duplicate_order_id_rows": duplicate_order_ids,
        "analysis_rows_with_negative_boxes": negative_boxes,
        "analysis_rows_with_nonpositive_price": zero_or_negative_price,
        "analysis_rows_with_discount_outside_0_100": invalid_discount,
        "analysis_rows_with_negative_amount": negative_amount,
        "revenue_sum_recorded_amount_only": round(float(analysis["Amount"].sum()), 2),
        "revenue_imputation": "none",
        "negative_box_policy": "retained and flagged for business review",
        "source_provenance": "not documented in repository; verify before external claims",
    }
    return analysis, quality


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="Data/Chocolate_Sales.csv")
    parser.add_argument("--output-dir", default="outputs")
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    cleaned, quality = clean_sales(args.input)
    cleaned.to_csv(output_dir / "chocolate_sales_cleaned.csv", index=False)
    (output_dir / "data_quality_report.json").write_text(
        json.dumps(quality, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps(quality, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
