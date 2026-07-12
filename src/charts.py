import matplotlib.pyplot as plt
import pandas as pd
import os


def ensure_charts_reports_folder_exists() -> None:
    os.makedirs("reports", exist_ok=True)

def create_revenue_by_category_chart(revenue_by_category_df: pd.DataFrame,) -> None:
    fig, ax = plt.subplots(figsize=(8, 5),)

    bars = ax.bar(revenue_by_category_df["category"], revenue_by_category_df["total_revenue"])
    ax.bar_label(bars,fmt="$%.0f",padding=3,)

    ax.set_title("Revenue by Category")
    ax.set_xlabel("Category")
    ax.tick_params(axis="x", labelrotation=45)
    ax.set_ylabel("Revenue")
    fig.tight_layout()
    ensure_charts_reports_folder_exists()
    fig.savefig("reports/revenue_by_category.png")
    plt.close(fig)

def create_best_selling_products_chart(best_selling_products_df: pd.DataFrame,) -> None:
    fig, ax = plt.subplots(figsize=(8, 5),)

    bars = ax.barh(best_selling_products_df["product_name"], best_selling_products_df["units_sold"])
    ax.bar_label(bars,fmt="%.0f",padding=3,)
    ax.set_title("Best selling products")
    ax.set_xlabel("Units sold")
    ax.set_ylabel("Product name")
    ax.invert_yaxis()
    fig.tight_layout()
    ensure_charts_reports_folder_exists()
    fig.savefig("reports/best_selling_products.png")
    plt.close(fig)

def create_monthly_revenue_chart(monthly_revenue_df: pd.DataFrame,) -> None:
    fig, ax = plt.subplots(figsize=(8, 5),)

    ax.plot(monthly_revenue_df["payment_month"], monthly_revenue_df["month_payment"],marker="o",)
    ax.set_title("Monthly revenue")
    ax.set_xlabel("Month")
    ax.tick_params(axis="x", labelrotation=45)
    ax.set_ylabel("Revenue")
    fig.tight_layout()
    ensure_charts_reports_folder_exists()
    fig.savefig("reports/monthly_revenue.png")
    plt.close(fig)


       