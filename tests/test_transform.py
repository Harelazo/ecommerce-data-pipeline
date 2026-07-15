
import pandas as pd
from src.transform import(
    clean_order_items,
    clean_customers
)



def test_clean_order_items_calculates_line_total() -> None:
    test_order_items_data = {
        'order_item_id': [1, 2, 3],
        'order_id': [1, 2, 3],
        'product_id': [1, 2, 3],
        'quantity': [1, 2, 3],
        'unit_price': [4200, 120, 80]
    }
    test_order_items_df = pd.DataFrame(test_order_items_data)
    result = clean_order_items(test_order_items_df)
    assert result.at[1, 'line_total'] == 240

def test_clean_order_items_converts_invalid_quantity_to_missing() -> None:
    test_order_items_data = {
        'order_item_id': [1],
        'order_id': [1],
        'product_id': [1],
        'quantity': ["hjbhjvhvjmnbhbhhjbnmbmnbnv"],
        'unit_price': [4200]
    }
    test_order_items_df = pd.DataFrame(test_order_items_data)
    result = clean_order_items(test_order_items_df)
    assert pd.isna(result.at[0, "quantity"])


def test_clean_customers_lowercase_and_whitespace() -> None:
    customers_dict = {
        'customer_id': [1, 2],
        'first_name': ['David  ', 'Sarah'],
        'last_name': ['Cohen', 'Levi'],
        'email': ['david.cohen@example.com', 'Sarah.Levi@example.com     '],
        'city': ['Tel Aviv', 'Jerusalem'],
        'signup_date': ['2025-12-10', '2025-12-18']
    }
    test_customers_df = pd.DataFrame(customers_dict)
    result = clean_customers(test_customers_df)
    assert result.iloc[0]["first_name"] == "David"
    assert result.iloc[1]["email"] == "sarah.levi@example.com"


def test_clean_customers_valid_date() -> None:
    customers_dict = {
        'customer_id': [1, 2],
        'first_name': ['David  ', 'Sarah'],
        'last_name': ['Cohen', 'Levi'],
        'email': ['david.cohen@example.com', 'Sarah.Levi@example.com     '],
        'city': ['Tel Aviv', 'Jerusalem'],
        'signup_date': ['2025-12-10', 'yesterday']
    }
    test_customers_df = pd.DataFrame(customers_dict)
    result = clean_customers(test_customers_df)
    assert result.iloc[0]["signup_date"] == pd.Timestamp("2025-12-10")
    assert pd.isna(result.iloc[1]["signup_date"])

