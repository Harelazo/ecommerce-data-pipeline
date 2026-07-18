#        python -m pytest tests/test_export.py -v

from pathlib import Path
import pandas as pd
import src.export as export_module



def test_export_dataframe_to_csv_creates_correct_file(isolated_working_directory: Path,) -> None:
    source_df = pd.DataFrame({
    "name": ["Maya", "Daniel"],
    "score": [90, 85],
    })
    filename = "test_scores.csv"
    output_path = isolated_working_directory / "reports" / filename
    export_module.export_dataframe_to_csv(source_df,filename,)
    assert output_path.is_file()
    result_df = pd.read_csv(output_path)
    pd.testing.assert_frame_equal(result_df,source_df,)



def test_export_reports_to_excel_creates_expected_sheets(isolated_working_directory: Path,) -> None:

    orders_by_status_df = pd.DataFrame({
    "order_status": ["completed", "pending"],
    "number_of_orders": [5, 2],
})
    revenue_by_category_df = pd.DataFrame({
    "category": ["Electronics", "Furniture"],
    "total_revenue": [5000.0, 1200.0],
})
    best_selling_products_df = pd.DataFrame({
    "product_id": [1, 2],
    "product_name": ["Laptop", "Mouse"],
    "units_sold": [8, 5],
})
    output_path = (
    isolated_working_directory
    / "reports"
    / "ecommerce_analytics.xlsx"
)
    export_module.export_reports_to_excel(
        orders_by_status_df,
        revenue_by_category_df,
        best_selling_products_df,
    )
    assert output_path.is_file()
    excel_file = pd.ExcelFile(output_path)

    assert excel_file.sheet_names == [
    "Orders by status",
    "Revenue by category",
    "Best selling products",
]
    orders_result_df = pd.read_excel(
    output_path,
    sheet_name="Orders by status",
)
    revenue_by_category_result_df = pd.read_excel(
    output_path,
    sheet_name="Revenue by category",
)
    best_selling_products_result_df = pd.read_excel(
    output_path,
    sheet_name="Best selling products",
)
    pd.testing.assert_frame_equal(
    orders_result_df,
    orders_by_status_df,
)
    pd.testing.assert_frame_equal(
        revenue_by_category_result_df,
        revenue_by_category_df,
        check_dtype=False
    )

    pd.testing.assert_frame_equal(
        best_selling_products_result_df,
        best_selling_products_df,
    )