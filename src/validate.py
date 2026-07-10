import pandas as pd

def check_missing_values(df: pd.DataFrame, table_name: str) -> pd.DataFrame:
    missing_counts = df.isna().sum()

    report_df = pd.DataFrame({
        "table_name": table_name,
        "column_name": missing_counts.index,
        "missing_count": missing_counts.values 
    })
    filtered_report = report_df[report_df["missing_count"] > 0]
    
    return filtered_report

def check_duplicate_ids(df: pd.DataFrame, table_name: str, id_column: str) -> pd.DataFrame:
    
    duplicate_rows = df[df[id_column].duplicated(keep=False)].copy()
    duplicate_rows["table_name"] = table_name
    duplicate_rows["issue"] = "duplicate_id"
    return duplicate_rows

def check_invalid_foreign_keys(df: pd.DataFrame, table_name: str, fk_column: str,reference_df: pd.DataFrame, reference_column: str) -> pd.DataFrame:
    invalid_foreign_keys = df[~df[fk_column].isin(reference_df[reference_column])].copy()

    invalid_foreign_keys["table_name"] = table_name
    invalid_foreign_keys["issue"] = "invalid_foreign_key"
    return invalid_foreign_keys

def run_basic_validations(customers_df: pd.DataFrame, products_df: pd.DataFrame, orders_df: pd.DataFrame, order_items_df: pd.DataFrame, payments_df: pd.DataFrame) -> pd.DataFrame:
    report_list = []
    report_list.append(check_missing_values(customers_df, "Customers"))
    report_list.append(check_missing_values(products_df, "Products"))
    report_list.append(check_missing_values(orders_df, "Orders"))
    report_list.append(check_missing_values(order_items_df, "Order_items"))
    report_list.append(check_missing_values(payments_df, "Payments"))

    report_list.append(check_duplicate_ids(customers_df, "Customers", "customer_id"))
    report_list.append(check_duplicate_ids(products_df, "Products","product_id" ))
    report_list.append(check_duplicate_ids(orders_df, "Orders","order_id" ))
    report_list.append(check_duplicate_ids(order_items_df, "Order_items", "order_item_id"))
    report_list.append(check_duplicate_ids(payments_df, "Payments","payment_id" ))

    report_list.append(check_invalid_foreign_keys(orders_df, "Orders","customer_id",customers_df,"customer_id"))
    report_list.append(check_invalid_foreign_keys(order_items_df, "Order_items","order_id", orders_df,"order_id"))
    report_list.append(check_invalid_foreign_keys(order_items_df, "Order_items","product_id", products_df,"product_id"))
    report_list.append(check_invalid_foreign_keys(payments_df, "Payments","order_id", orders_df,"order_id"))

    final_report = pd.concat(report_list, ignore_index=True)
    return final_report






