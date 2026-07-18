#                   python -m src.main
#     source .venv/bin/activate
import sqlite3
import logging
import pandas as pd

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
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)
logging.getLogger("matplotlib").setLevel(logging.WARNING)


def run_pipeline() -> bool:
    logger.info("Pipeline started")
    try:
        customers_data = clean_customers(csv_to_df("raw_data/customers.csv"))
        logger.info("Customers prepared with %d rows",len(customers_data),)
        products_data = clean_products(csv_to_df("raw_data/products.csv"))
        logger.info("Products prepared with %d rows",len(products_data),)
        orders_data = clean_orders(csv_to_df("raw_data/orders.csv"))
        logger.info("Orders prepared with %d rows",len(orders_data),)
        order_items_data = clean_order_items(csv_to_df("raw_data/order_items.csv"))
        logger.info("Order items prepared with %d rows",len(order_items_data),)
        payments_data = clean_payments(csv_to_df("raw_data/payments.csv"))
        logger.info("Payments prepared with %d rows",len(payments_data),)
    except FileNotFoundError:
        logger.error("Pipeline stopped during data preparation")
        return False
        
    logger.info("Basic validation started")
    basic_validation = run_basic_validations(customers_data,products_data,orders_data, order_items_data,payments_data)
 
    if basic_validation.empty:
        logger.info("Validation passed: no issues found.")
        try:
            logger.info("Database initialization started")
            initialize_database()
            clear_all_tables()        
            logger.info("Existing database rows cleared")
            logger.info("Database loading started")
            load_customers(customers_data)
            load_products(products_data)
            load_orders(orders_data)
            load_order_items(order_items_data)
            load_payments(payments_data)
        except sqlite3.Error as error:
            logger.error("Database stage failed: %s", error)
            return False            

        logger.info("Data loaded successfully")
        logger.info("Pipeline completed successfully")


        return True
    else:
        logger.warning("Validation failed with %d issues",len(basic_validation),)
        print_dataframe("VALIDATION REPORT", basic_validation)
        return False






def main() -> None:
    pipeline_succeeded = run_pipeline()
    if pipeline_succeeded:
        try:
            show_analytics_summary()
        except OSError:
            logger.error("Report generation stopped because an output file could not be created")
        except pd.errors.DatabaseError as error:
            logger.error("Report generation stopped because an analytics query failed: %s",error,)
        else:
            logger.info("Report generation completed successfully")

if __name__ == "__main__":
    main()  



