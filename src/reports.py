
from src.display import(
    print_dataframe,
)
from src.analytics import (
    get_orders_by_status_df,
    get_total_revenue_df,
    get_revenue_by_payment_method_df,
    get_average_order_value_df,
    get_revenue_by_category_df,
    get_best_selling_products_df,
    get_customer_order_totals_df,
    get_all_customer_spending_df,
    get_high_value_customers_df,
    get_monthly_revenue_df,
    get_orders_with_size_df,
    get_order_size_summary_df,
)

def show_analytics_summary() -> None:
    print_dataframe("Orders by status", get_orders_by_status_df())
    print_dataframe("Revenue by category", get_revenue_by_category_df())
    print_dataframe("Best-selling products", get_best_selling_products_df())



