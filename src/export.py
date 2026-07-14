
from pathlib import Path
import pandas as pd
import logging
logger = logging.getLogger(__name__)

def export_dataframe_to_csv(df: pd.DataFrame, filename: str) -> None:

    output_folder = Path("reports")
    output_path = output_folder / filename
    try:
        output_folder.mkdir (parents=True,exist_ok=True,)
        df.to_csv(output_path, index=False)
    except OSError as error:
        logger.error("Could not save csv to %s: %s",output_path,error,)
        raise
    else:
        logger.info("CSV created successfully: %s", output_path)




def export_reports_to_excel(
    orders_by_status_df: pd.DataFrame,
    revenue_by_category_df: pd.DataFrame,
    best_selling_products_df: pd.DataFrame,
) -> None:
    output_folder = Path("reports")
    output_path = output_folder / "ecommerce_analytics.xlsx"
    try:
        output_folder.mkdir (parents=True,exist_ok=True,)
        with pd.ExcelWriter(output_path) as writer:
            orders_by_status_df.to_excel(
                writer,
                sheet_name="Orders by status",
                index=False,
            )

            revenue_by_category_df.to_excel(
                writer,
                sheet_name="Revenue by category",
                index=False,
            )     
            best_selling_products_df.to_excel(
                writer,
                sheet_name="Best selling products",
                index=False,
            )
    except OSError as error:
        logger.error("Could not save Excel to %s: %s",output_path,error,)
        raise
    else:
        logger.info("Excel created successfully: %s", output_path)

