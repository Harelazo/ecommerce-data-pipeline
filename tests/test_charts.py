from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import src.charts as charts




def test_create_revenue_by_category_chart_creates_valid_png(isolated_working_directory: Path,) -> None:
    revenue_by_category_df = pd.DataFrame({
    "category": [
        "Electronics",
        "Furniture",
    ],
    "total_revenue": [
        5000.0,
        1200.0,
    ],
    })
    output_path = (
        isolated_working_directory
        / "reports"
        / "revenue_by_category.png"
    )
    charts.create_revenue_by_category_chart(revenue_by_category_df,)

    assert output_path.is_file()
    assert output_path.stat().st_size > 0
    image_array = plt.imread(output_path)
    assert image_array.size > 0



