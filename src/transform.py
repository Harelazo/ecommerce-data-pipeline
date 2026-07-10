import pandas as pd

def clean_customers(customers_df: pd.DataFrame) -> pd.DataFrame:
    df = customers_df.copy()
    df = df.map(lambda x: x.strip() if isinstance(x, str) else x)
    df['email'] =df['email'].str.lower()
    df['signup_date'] = pd.to_datetime(df['signup_date'], errors='coerce')
    return df

def clean_products(products_df: pd.DataFrame) -> pd.DataFrame:
    df = products_df.copy()
    df = df.map(lambda x: x.strip() if isinstance(x, str) else x)   
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    return df

def clean_orders(orders_df: pd.DataFrame) -> pd.DataFrame:
    df = orders_df.copy()
    df = df.map(lambda x: x.strip() if isinstance(x, str) else x)   
    df['order_id'] = pd.to_numeric(df['order_id'], errors='coerce')
    df['customer_id'] = pd.to_numeric(df['customer_id'], errors='coerce')
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    df['order_status'] =df['order_status'].str.lower()

    return df

def clean_order_items(order_items_df: pd.DataFrame) -> pd.DataFrame:
    df = order_items_df.copy()
    df = df.map(lambda x: x.strip() if isinstance(x, str) else x)
    df['order_item_id'] = pd.to_numeric(df['order_item_id'], errors='coerce')
    df['order_id'] = pd.to_numeric(df['order_id'], errors='coerce')
    df['product_id'] = pd.to_numeric(df['product_id'], errors='coerce')
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
    df['unit_price'] = pd.to_numeric(df['unit_price'], errors='coerce')
    df["line_total"] = df["quantity"] * df["unit_price"]
    return df

def clean_payments(payments_df: pd.DataFrame) -> pd.DataFrame:
    df = payments_df.copy()
    df = df.map(lambda x: x.strip() if isinstance(x, str) else x)   
    df['payment_id'] = pd.to_numeric(df['payment_id'], errors='coerce')
    df['order_id'] = pd.to_numeric(df['order_id'], errors='coerce')
    df['payment_date'] = pd.to_datetime(df['payment_date'], errors='coerce')
    df['payment_method'] =df['payment_method'].str.lower()
    df['payment_status'] =df['payment_status'].str.lower()
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
    return df











