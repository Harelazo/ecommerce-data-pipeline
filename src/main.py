#                   python -m src.main
#     source venv/bin/activate


from src.extract import (
    csv_to_df
)
from src.display import(
    print_dataframe,
)
from src.transform import(
    clean_customers,
    clean_products,
    clean_orders,
    clean_order_items,
    clean_payments
)
from src.validate import(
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
from src.reports import(
    show_analytics_summary,
)



def run_pipeline() -> bool:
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
        return True
    else:
        print_dataframe("VALIDATION REPORT", basic_validation)
        return False


def main() -> None:
    pipeline_succeeded = run_pipeline()

    if pipeline_succeeded:
        show_analytics_summary()


if __name__ == "__main__":
    main()
