import os   
import logging
import pandas as pd


logger = logging.getLogger(__name__)

def csv_to_df(file_path: str) -> pd.DataFrame:
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        logger.error("File not found: %s", file_path)
        raise
    else:
        logger.info("DataFrame loaded successfully from %s", file_path)
        return df



def load_customers() -> pd.DataFrame:
    file_path = "raw_data/customers.csv"

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)


def load_products() -> pd.DataFrame:
    file_path = "raw_data/products.csv"

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)


def load_orders() -> pd.DataFrame:
    file_path = "raw_data/orders.csv"

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)


def load_order_items() -> pd.DataFrame:
    file_path = "raw_data/order_items.csv"

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)


def load_payments() -> pd.DataFrame:
    file_path = "raw_data/payments.csv"

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)