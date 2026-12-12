from pathlib import Path


SQL_PATH = Path(__file__).resolve().parents[1] / "SQL" / "Query_chocolate_sales.sql"


def test_sql_labels_amount_as_revenue_not_profit():
    sql = SQL_PATH.read_text(encoding="utf-8").lower()
    assert "sum(amount) as recorded_revenue" in sql
    assert "sum(amount) as profit" not in sql


def test_sql_quality_checks_cover_negative_quantities_and_missing_dates():
    sql = SQL_PATH.read_text(encoding="utf-8").lower()
    assert "boxes_shipped < 0" in sql
    assert "order_date is null" in sql
    assert "amount is null" in sql


def test_sql_view_definition_starts_a_new_batch():
    sql = SQL_PATH.read_text(encoding="utf-8").upper()
    assert "GO\nCREATE OR ALTER VIEW" in sql


def test_sql_uses_the_documented_import_table():
    sql = SQL_PATH.read_text(encoding="utf-8").lower()
    assert "dbo.chocolate_sales_table" in sql
