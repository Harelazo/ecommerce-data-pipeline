
import pandas as pd

from src.validate import(
    check_duplicate_ids,
    check_missing_values,
    check_invalid_foreign_keys,
    run_basic_validations

)


def test_check_missing_values_reports_correct_column_and_count() -> None:
    test_data = {
        'order_item_id': [1],
        'order_id': [None],
        'product_id': [1],
        'quantity': [12],
        'unit_price': [4200]
    }
    test_df = pd.DataFrame(test_data)
    result = check_missing_values(test_df, "test_check_missing_values")
    assert len(result) == 1
    assert result.iloc[0]["missing_count"] == 1
    assert result.iloc[0]["column_name"] == "order_id"


def test_check_missing_values_is_empty() -> None:
    test_data = {
        'order_item_id': [1],
        'order_id': [232],
        'product_id': [1],
        'quantity': [12],
        'unit_price': [4200]
    }
    test_df = pd.DataFrame(test_data)
    result = check_missing_values(test_df, "test_check_missing_values")
    assert result.empty 

def test_check_duplicate_ids_returns_all_duplicate_rows() -> None:
    test_data = {
        'order_item_id': [1, 2, 2],
        'order_id': [1, 2, 3],
        'product_id': [1, 2, 3],
        'quantity': [1, 2, 3],
        'unit_price': [4200, 120, 80]
    }
    test_df = pd.DataFrame(test_data)
    result = check_duplicate_ids(test_df, "test_check_duplicate_values","order_item_id")
    assert len(result) == 2
    assert set(result["order_item_id"]) == {2}
    assert set(result["issue"]) == {"duplicate_id"}


def test_check_invalid_foreign_keys_returns_unmatched_row() -> None:
    test_data = {
        'order_item_id': [1, 2, 2],
        'order_id': [1, 2, 3],
        'product_id': [1, 2, 984844],
        'quantity': [1, 2, 3],
        'unit_price': [4200, 120, 80]
    }
    test_data_2 = {
        'product_id': [1, 2, 3 ,4 ,5 ,6]
    }

    test_df = pd.DataFrame(test_data)
    test_df_2 = pd.DataFrame(test_data_2)
    result = check_invalid_foreign_keys(test_df, "test_invalid_foreign_keys","product_id",test_df_2,"product_id")
    assert len(result) == 1
    assert result.iloc[0]["product_id"] == 984844
    assert result.iloc[0]["issue"] == "invalid_foreign_key"


def test_run_basic_validations_returns_an_empty_report() -> None:
    order_items_dict = {
        'order_item_id': [1],
        'order_id': [1],
        'product_id': [1],
        'quantity': [1],
        'unit_price': [4200]
    }
    df_order_items = pd.DataFrame(order_items_dict)
    orders_dict = {
    'order_id': [1],
    'customer_id': [1],
    'order_date': ['2026-01-05'],
    'order_status': ['completed']
}
    df_orders = pd.DataFrame(orders_dict)
    customers_dict = {
        'customer_id': [1],
        'first_name': ['David'],
        'last_name': ['Cohen'],
        'email': ['david.cohen@example.com'],
        'city': ['Tel Aviv'],
        'signup_date': ['2025-12-10']
    }
    df_customers = pd.DataFrame(customers_dict)
    payments_dict = {
    'payment_id': [1],
    'order_id': [1],
    'payment_date': ['2026-01-05'],
    'payment_method': ['credit_card'],
    'payment_status': ['paid'],
    'amount': [4200]
}
    df_payments = pd.DataFrame(payments_dict)
    products_dict = {
    'product_id': [1],
    'product_name': ['Laptop'],
    'category': ['Electronics'],
    'price': [4200]
}
    df_products = pd.DataFrame(products_dict)
    final_result = run_basic_validations(df_customers,df_products,df_orders, df_order_items,df_payments)

    assert final_result.empty




def test_run_basic_validations_reports_invalid_order_customer_id() -> None:
    order_items_dict = {
        'order_item_id': [1],
        'order_id': [1],
        'product_id': [1],
        'quantity': [1],
        'unit_price': [4200]
    }
    df_order_items = pd.DataFrame(order_items_dict)
    orders_dict = {
    'order_id': [1],
    'customer_id': [7443793884],
    'order_date': ['2026-01-05'],
    'order_status': ['completed']
}
    df_orders = pd.DataFrame(orders_dict)
    customers_dict = {
        'customer_id': [1],
        'first_name': ['David'],
        'last_name': ['Cohen'],
        'email': ['david.cohen@example.com'],
        'city': ['Tel Aviv'],
        'signup_date': ['2025-12-10']
    }
    df_customers = pd.DataFrame(customers_dict)
    payments_dict = {
    'payment_id': [1],
    'order_id': [1],
    'payment_date': ['2026-01-05'],
    'payment_method': ['credit_card'],
    'payment_status': ['paid'],
    'amount': [4200]
}
    df_payments = pd.DataFrame(payments_dict)
    products_dict = {
    'product_id': [1],
    'product_name': ['Laptop'],
    'category': ['Electronics'],
    'price': [4200]
}
    df_products = pd.DataFrame(products_dict)
    report = run_basic_validations(df_customers,df_products,df_orders, df_order_items,df_payments)
    final_result = report[report['issue'] == 'invalid_foreign_key']

    assert len(final_result) == 1 
    assert final_result.iloc[0]["table_name"] == "Orders"
    assert final_result.iloc[0]["customer_id"] == 7443793884



