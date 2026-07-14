import logging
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
from src.charts import(
    create_revenue_by_category_chart,
    create_best_selling_products_chart,
    create_monthly_revenue_chart,
)
from src.export import(
    export_dataframe_to_csv,
    export_reports_to_excel
)
logger = logging.getLogger(__name__)

def show_analytics_summary() -> None:
    logger.info("Analytics summary has started")


    orders_by_status_df = get_orders_by_status_df()
    logger.info("Orders by status report prepared with %d rows",len(orders_by_status_df),)
    print_dataframe("Orders by status", orders_by_status_df)
    export_dataframe_to_csv(orders_by_status_df,"orders_by_status.csv")


    revenue_by_category_df = get_revenue_by_category_df()
    logger.info("Revenue by category report prepared with %d rows",len(revenue_by_category_df),)
    print_dataframe("Revenue by category", revenue_by_category_df)
    export_dataframe_to_csv(revenue_by_category_df,"revenue_by_category.csv")
    create_revenue_by_category_chart(revenue_by_category_df)

    best_selling_products_df = get_best_selling_products_df()
    logger.info("Best selling products report prepared with %d rows",len(best_selling_products_df),)
    print_dataframe("Best-selling products", best_selling_products_df)
    export_dataframe_to_csv(best_selling_products_df,"best_selling_products.csv")
    create_best_selling_products_chart(best_selling_products_df )

    export_reports_to_excel(orders_by_status_df,revenue_by_category_df,best_selling_products_df)

    monthly_revenue_df = get_monthly_revenue_df()
    logger.info("Monthly revenue report prepared with %d rows",len(monthly_revenue_df),)
    create_monthly_revenue_chart(monthly_revenue_df)

    logger.info("Analytics summary completed successfully")

