#                 python -m src.main
import pandas as pd
from tabulate import tabulate

from src.extract import (
    csv_to_df
)

from src.transform import(
    clean_customers,
    clean_products,
    clean_orders,
    clean_order_items,
    clean_payments
)
from src.validate import(
    check_missing_values,
    check_duplicate_ids,
    check_invalid_foreign_keys,
    run_basic_validations,
)
from src.database import(
    initialize_database,
    clear_all_tables,
)
from src.load import(
    load_customers,
    load_products,
    load_orders,
    load_order_items,
    load_payments
)
def print_dataframe(title: str, df) -> None:
    print()
    print(title)
    print("-" * len(title))
    print()

    if df.empty:
        print("No data found.")
        return

    clean_df = df.copy()
    print(tabulate(
        clean_df,
        headers="keys",
        tablefmt="rounded_grid",
        showindex=False,
        stralign="center",
        numalign="center",
    ))

customers_data = clean_customers(csv_to_df("raw_data/customers.csv"))
products_data = clean_products(csv_to_df("raw_data/products.csv"))
orders_data = clean_orders(csv_to_df("raw_data/orders.csv"))
order_items_data = clean_order_items(csv_to_df("raw_data/order_items.csv"))
payments_data = clean_payments(csv_to_df("raw_data/payments.csv"))

basic_validation = run_basic_validations(customers_data,products_data,orders_data, order_items_data,payments_data)

if basic_validation.empty:
    print("Validation passed: no issues found.")
    initialize_database()
    clear_all_tables()
    load_customers(customers_data)
    load_products(products_data)
    load_orders(orders_data)
    load_order_items(order_items_data)
    load_payments(payments_data)
    print("Data loaded successfully")
else:
    print_dataframe("VALIDATION REPORT", basic_validation)


