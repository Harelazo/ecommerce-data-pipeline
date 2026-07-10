import pandas as pd
import sqlite3
from src.database import(
    create_connection,
)
def load_customers(customers_df: pd.DataFrame) -> None:
        connection = create_connection("data/ecommerce.db")
        customers_df.to_sql(
            name="customers",
            con=connection,
            if_exists="append",
            index=False,
        )
        connection.commit()
        connection.close()

def load_products(products_df: pd.DataFrame) -> None:
        connection = create_connection("data/ecommerce.db")
        products_df.to_sql(
            name="products",
            con=connection,
            if_exists="append",
            index=False,
        )
        connection.commit()
        connection.close()

def load_orders(orders_df: pd.DataFrame) -> None:
        connection = create_connection("data/ecommerce.db")
        orders_df.to_sql(
            name="orders",
            con=connection,
            if_exists="append",
            index=False,
        )
        connection.commit()
        connection.close()

def load_order_items(order_items_df: pd.DataFrame) -> None:
        connection = create_connection("data/ecommerce.db")
        order_items_df.to_sql(
            name="order_items",
            con=connection,
            if_exists="append",
            index=False,
        )
        connection.commit()
        connection.close()

def load_payments(payments_df: pd.DataFrame) -> None:
        connection = create_connection("data/ecommerce.db")
        payments_df.to_sql(
            name="payments",
            con=connection,
            if_exists="append",
            index=False,
        )
        connection.commit()
        connection.close()






