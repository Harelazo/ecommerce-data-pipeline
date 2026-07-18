import sqlite3
import src.database as database
import pandas as pd
import src.load as load
import src.analytics as analytics
from pathlib import Path
import pytest


@pytest.fixture
def initialized_test_database(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> Path:
    temporary_database_path = tmp_path / "test_ecommerce.db"

    def create_temporary_connection() -> sqlite3.Connection:
        return sqlite3.connect(temporary_database_path)

    monkeypatch.setattr(
        database,
        "create_connection",
        create_temporary_connection,
    )

    monkeypatch.setattr(
        load,
        "create_connection",
        create_temporary_connection,
    )

    monkeypatch.setattr(
        analytics,
        "create_connection",
        create_temporary_connection,
    )

    database.initialize_database()

    return temporary_database_path



def test_initialize_database_creates_all_tables(
    tmp_path,
    monkeypatch,
) -> None:
    temporary_database_path = tmp_path / "test_ecommerce.db"

    def create_temporary_connection() -> sqlite3.Connection:
        return sqlite3.connect(temporary_database_path)

    monkeypatch.setattr(
        database,
        "create_connection",
        create_temporary_connection,
    )

    database.initialize_database()

    with sqlite3.connect(temporary_database_path) as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table';
        """)

        rows = cursor.fetchall()

    table_names = {row[0] for row in rows}

    expected_table_names = {
        "customers",
        "products",
        "orders",
        "order_items",
        "payments",
    }

    assert table_names == expected_table_names




def test_load_customers_inserts_customer_into_database(initialized_test_database: Path,) -> None:

    customers_data = {
        "customer_id": [1],
        "first_name": ["Maya"],
        "last_name": ["Levi"],
        "email": ["maya@example.com"],
        "city": ["Haifa"],
        "signup_date": ["2026-01-10"],
    }
    customers_df = pd.DataFrame(customers_data)
    load.load_customers(customers_df)
    with sqlite3.connect(initialized_test_database) as connection:
        result_df = pd.read_sql_query(
        "SELECT * FROM customers;",
        connection,
        )
    assert len(result_df) == 1
    assert result_df.iloc[0]["customer_id"] == 1
    assert result_df.iloc[0]["email"] == "maya@example.com"


def test_get_total_revenue_returns_only_paid_revenue(
    initialized_test_database: Path,
) -> None:
   

    customers_df = pd.DataFrame({
        "customer_id": [1],
        "first_name": ["Maya"],
        "last_name": ["Levi"],
        "email": ["maya@example.com"],
        "city": ["Haifa"],
        "signup_date": ["2026-01-10"],
    })
    orders_df = pd.DataFrame({
        "order_id": [10],
        "customer_id": [1],
        "order_date": ["2026-02-01"],
        "order_status": ["completed"],
    })
    payments_df = pd.DataFrame({
        "payment_id": [1, 2, 3],
        "order_id": [10, 10, 10],
        "payment_date": [
            "2026-02-01",
            "2026-02-01",
            "2026-02-02",
        ],
        "payment_method": [
            "credit_card",
            "credit_card",
            "paypal",
        ],
        "payment_status": [
            "paid",
            "failed",
            "paid",
        ],
        "amount": [
            100.0,
            900.0,
            250.0,
        ],
        })
    load.load_customers(customers_df)
    load.load_orders(orders_df)
    load.load_payments(payments_df)
    result_df =  analytics.get_total_revenue_df()
    assert list(result_df.columns) == ["total_revenue"]
    assert result_df.iloc[0]["total_revenue"] == 350



def test_get_revenue_by_category_groups_and_sorts_revenue(initialized_test_database: Path,) -> None:
    products_df = pd.DataFrame({
        "product_id": [1, 2, 3],
        "product_name": [
            "Laptop",
            "Mouse",
            "Desk",
        ],
        "category": [
            "Electronics",
            "Electronics",
            "Furniture",
        ],
        "price": [
            1000.0,
            50.0,
            400.0,
        ],
    })
    order_items_df = pd.DataFrame({
        "order_item_id": [1, 2, 3],
        "order_id": [10, 10, 11],
        "product_id": [1, 2, 3],
        "quantity": [1, 2, 1],
        "unit_price": [1000.0, 50.0, 400.0],
        "line_total": [1000.0, 100.0, 400.0],
    })

    load.load_products(products_df)
    load.load_order_items(order_items_df)
    result_df =  analytics.get_revenue_by_category_df()
    assert list(result_df.columns) == ["category","total_revenue",]
    assert len(result_df) == 2
    assert list(result_df["category"]) == ["Electronics","Furniture",]
    assert result_df.iloc[0]["total_revenue"] == 1100
    assert result_df.iloc[1]["total_revenue"] == 400



def test_get_high_value_customers_filters_by_paid_spending_threshold(initialized_test_database: Path,) -> None:

    customers_df = pd.DataFrame({
        "customer_id": [1, 2, 3],
        "first_name": ["Maya", "Daniel", "Noa"],
        "last_name": ["Levi", "Cohen", "Bar"],
        "email": [
            "maya@example.com",
            "daniel@example.com",
            "noa@example.com",
        ],
        "city": ["Haifa", "Tel Aviv", "Jerusalem"],
        "signup_date": [
            "2026-01-01",
            "2026-01-02",
            "2026-01-03",
        ],
    })
    orders_df = pd.DataFrame({
        "order_id": [10, 11, 12, 13],
        "customer_id": [1, 1, 2, 3],
        "order_date": [
            "2026-02-01",
            "2026-02-02",
            "2026-02-03",
            "2026-02-04",
        ],
        "order_status": [
            "completed",
            "completed",
            "completed",
            "completed",
        ],
    })
    payments_df = pd.DataFrame({
        "payment_id": [1, 2, 3, 4, 5],
        "order_id": [10, 11, 12, 13, 13],
        "payment_date": [
            "2026-02-01",
            "2026-02-02",
            "2026-02-03",
            "2026-02-04",
            "2026-02-04",
        ],
        "payment_method": [
            "credit_card",
            "paypal",
            "credit_card",
            "paypal",
            "credit_card",
        ],
        "payment_status": [
            "paid",
            "paid",
            "paid",
            "paid",
            "failed",
        ],
        "amount": [
            400.0,
            300.0,
            500.0,
            450.0,
            1000.0,
        ],
    })
    load.load_customers(customers_df)
    load.load_orders(orders_df)
    load.load_payments(payments_df)
    result_df = analytics.get_high_value_customers_df(500)
    assert list(result_df.columns) == ["customer_id","first_name","last_name","total_spent",]
    assert len(result_df) == 2
    assert list(result_df["first_name"]) == ["Maya","Daniel",]
    assert result_df.iloc[0]["total_spent"] == 700
    assert result_df.iloc[1]["total_spent"] == 500
    assert "Noa" not in set(result_df["first_name"])



