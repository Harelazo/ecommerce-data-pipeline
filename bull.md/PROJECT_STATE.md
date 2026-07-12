````markdown
# PROJECT_STATE.md

# Project Name

E-commerce Orders Data Pipeline / Mini Data Warehouse

---

# Project Goal

Build a practical Data Engineering portfolio project that processes raw e-commerce data into a clean, validated relational database and produces useful analytics, reports, exports, and visual outputs.

Final target:

```text
Raw CSV
→ Extract
→ Transform
→ Validate
→ Load into SQLite
→ SQL Analytics
→ Reports / Exports
→ Charts
→ Logging / Testing / Portfolio Polish
````

The project should demonstrate:

* ETL pipeline design
* data cleaning
* validation
* relational database loading
* SQL analytics
* modular architecture
* report generation
* file exports
* data visualization
* maintainable Python code
* professional GitHub presentation

---

# Current Status

**Sprint 8 completed.**

The project now includes:

* a complete ETL pipeline
* SQLite persistence
* SQL analytics
* terminal reports
* CSV exports
* a multi-sheet Excel workbook
* saved PNG charts
* expanded sample data for clearer trends

Current flow:

```text
Raw CSV
→ Extract
→ Transform
→ Validate
→ Initialize SQLite
→ Clear Existing Data
→ Load Data
→ Run SQL Analytics
→ Display Reports
→ Export CSV Reports
→ Export Excel Workbook
→ Generate PNG Charts
```

The database is rebuilt using a full-refresh strategy.

---

# Current Folder Structure

```text
ecommerce_data_pipeline/
│
├── raw_data/
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── payments.csv
│
├── data/
│   └── ecommerce.db
│
├── reports/
│   ├── orders_by_status.csv
│   ├── revenue_by_category.csv
│   ├── best_selling_products.csv
│   ├── ecommerce_analytics.xlsx
│   ├── revenue_by_category.png
│   ├── best_selling_products.png
│   └── monthly_revenue.png
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── database.py
│   ├── load.py
│   ├── analytics.py
│   ├── display.py
│   ├── export.py
│   ├── charts.py
│   └── reports.py
│
├── requirements.txt
├── README.md
├── DAILY_REPORT.md
├── PROJECT_STATE.md
└── LEARNING_PROFILE.md
```

---

# Current Architecture

```text
main.py
├── runs the ETL pipeline
├── stops when validation fails
└── starts reporting after a successful load

reports.py
├── selects reports
├── calls analytics functions
├── sends DataFrames to display.py
├── sends DataFrames to export.py
└── sends DataFrames to charts.py

analytics.py
├── executes read-only SQL queries
├── connects to SQLite
└── returns Pandas DataFrames

display.py
└── prints formatted DataFrames in the terminal

export.py
└── saves DataFrames as CSV and Excel files

charts.py
└── converts DataFrames into PNG charts
```

Dependency direction:

```text
main.py
├── extract.py
├── transform.py
├── validate.py
├── database.py
├── load.py
└── reports.py
    ├── analytics.py
    ├── display.py
    ├── export.py
    └── charts.py
```

Important rule:

```text
Other modules should not import from main.py.
```

`main.py` remains the application coordinator.

---

# Main Pipeline Flow

```python
def run_pipeline() -> bool:
    ...
```

`run_pipeline()` currently:

1. reads all raw CSV files
2. cleans and transforms the DataFrames
3. validates the data
4. stops if validation issues exist
5. initializes SQLite tables
6. clears existing table rows
7. loads the clean data
8. returns `True` on success
9. returns `False` on validation failure

The application entry point:

```python
def main() -> None:
    pipeline_succeeded = run_pipeline()

    if pipeline_succeeded:
        show_analytics_summary()


if __name__ == "__main__":
    main()
```

Reporting only runs after successful validation and loading.

---

# Module Responsibilities

## `extract.py`

Reads raw CSV files into Pandas DataFrames.

Current function:

* `csv_to_df()`

---

## `transform.py`

Cleans and standardizes raw data.

Current responsibilities:

* trim whitespace
* lowercase relevant text fields
* convert numeric columns
* convert date columns
* calculate `line_total`

Derived field:

```text
line_total = quantity × unit_price
```

The raw `order_items.csv` does not contain `line_total`.

It is created during transformation and loaded into SQLite.

---

## `validate.py`

Checks data quality before loading.

Current validation includes:

* missing values
* duplicate primary IDs
* invalid foreign keys

Main orchestration function:

* `run_basic_validations()`

The validation layer reports problems but does not modify the data.

---

## `database.py`

Responsible for SQLite infrastructure.

Current responsibilities:

* create database connections
* create all database tables
* initialize the database
* clear existing rows before loading

Current connection function:

```python
def create_connection() -> sqlite3.Connection:
    return sqlite3.connect("data/ecommerce.db")
```

The database path is currently centralized and hardcoded.

This is acceptable for the current stage.

---

## `load.py`

Loads transformed and validated DataFrames into SQLite.

Current functions:

* `load_customers()`
* `load_products()`
* `load_orders()`
* `load_order_items()`
* `load_payments()`

Uses:

```python
DataFrame.to_sql(
    if_exists="append",
    index=False,
)
```

Current load strategy:

```text
Delete existing rows
→ Load the current clean dataset
```

This is a full refresh.

---

## `analytics.py`

Contains read-only SQL analytics functions.

Current functions:

* `get_orders_by_status_df()`
* `get_total_revenue_df()`
* `get_revenue_by_payment_method_df()`
* `get_average_order_value_df()`
* `get_revenue_by_category_df()`
* `get_best_selling_products_df()`
* `get_customer_order_totals_df()`
* `get_all_customer_spending_df()`
* `get_high_value_customers_df(minimum_spending)`
* `get_monthly_revenue_df()`
* `get_orders_with_size_df()`
* `get_order_size_summary_df()`

All analytics functions:

* use `create_connection()`
* execute SQL against SQLite
* return Pandas DataFrames
* do not print
* do not export
* do not create charts
* do not modify the database

---

## `display.py`

Responsible for terminal presentation.

Current function:

* `print_dataframe()`

Responsibilities:

* print report titles
* handle empty DataFrames
* format results using `tabulate`
* keep terminal formatting outside analytics code

---

## `export.py`

Responsible for file persistence.

Current functions:

* `export_dataframe_to_csv()`
* `export_reports_to_excel()`

Responsibilities:

* ensure the `reports/` directory exists
* construct output paths
* save DataFrames as CSV
* save multiple DataFrames into one Excel workbook
* exclude the Pandas index
* overwrite previous outputs with the latest results

The export module:

* does not run analytics
* does not print DataFrames
* does not control application flow

---

## `charts.py`

Responsible for visual report generation.

Current functions:

* `ensure_charts_reports_folder_exists()`
* `create_revenue_by_category_chart()`
* `create_best_selling_products_chart()`
* `create_monthly_revenue_chart()`

Responsibilities:

```text
DataFrame
→ Matplotlib Figure and Axes
→ saved PNG file
```

The chart module:

* does not execute SQL
* does not read raw CSV files
* does not control the application flow
* does not modify analytics results

Current charts:

### Revenue by category

```text
reports/revenue_by_category.png
```

Uses:

```text
category
→ x-axis

total_revenue
→ bar height
```

Chart type:

```text
vertical bar chart
```

Exact values are displayed above the bars.

---

### Best-selling products

```text
reports/best_selling_products.png
```

Uses:

```text
product_name
→ y-axis

units_sold
→ bar width
```

Chart type:

```text
horizontal bar chart
```

`invert_yaxis()` places the best-selling product at the top.

---

### Monthly revenue

```text
reports/monthly_revenue.png
```

Uses:

```text
payment_month
→ x-axis

month_payment
→ y-axis
```

Chart type:

```text
line chart
```

Circular markers show individual monthly observations.

---

## `reports.py`

Responsible for selecting and coordinating report outputs.

Current orchestration pattern:

```text
analytics function
→ DataFrame variable
├── terminal display
├── CSV export
├── Excel export
└── chart generation
```

Important rule:

```text
Each analytics query should run once.
```

The returned DataFrame should be reused for all required outputs.

Current selected outputs include:

* orders by status
* revenue by category
* best-selling products
* monthly revenue chart

---

# Current Generated Outputs

## CSV

```text
reports/orders_by_status.csv
reports/revenue_by_category.csv
reports/best_selling_products.csv
```

Each CSV:

* contains one analytics table
* excludes the Pandas index
* is overwritten on the next successful run

---

## Excel

```text
reports/ecommerce_analytics.xlsx
```

Current sheets:

```text
Orders by Status
Revenue by Category
Best Selling Products
```

The workbook is created using one shared `pd.ExcelWriter`.

---

## PNG Charts

```text
reports/revenue_by_category.png
reports/best_selling_products.png
reports/monthly_revenue.png
```

The figures are saved and then explicitly closed:

```python
plt.close(fig)
```

This prevents unnecessary figure objects from remaining in memory.

---

# Expanded Sample Data

The raw datasets were expanded to approximately 20 rows each:

```text
customers.csv
products.csv
orders.csv
order_items.csv
payments.csv
```

The expanded data includes:

* more customers
* more products
* more categories
* orders across several months
* different order statuses
* several payment methods
* paid, failed, and pending payments
* larger differences in quantity and revenue

The purpose is to make reports and charts more meaningful.

The dataset preserves the main relationships:

```text
customers.customer_id
→ orders.customer_id
```

```text
orders.order_id
→ order_items.order_id
```

```text
products.product_id
→ order_items.product_id
```

```text
orders.order_id
→ payments.order_id
```

Payment totals are aligned with the associated order-item totals.

---

# Database Schema

## `customers`

* `customer_id`
* `first_name`
* `last_name`
* `email`
* `city`
* `signup_date`

## `products`

* `product_id`
* `product_name`
* `category`
* `price`

## `orders`

* `order_id`
* `customer_id`
* `order_date`
* `order_status`

## `order_items`

* `order_item_id`
* `order_id`
* `product_id`
* `quantity`
* `unit_price`
* `line_total`

## `payments`

* `payment_id`
* `order_id`
* `payment_date`
* `payment_method`
* `payment_status`
* `amount`

All tables have primary keys.

Required fields use `NOT NULL`.

Foreign-key relationships are currently validated in Python before loading.

---

# SQL Concepts Already Practiced

Sprint 6 covered:

* `SELECT`
* `FROM`
* `WHERE`
* `ORDER BY`
* `GROUP BY`
* `COUNT`
* `SUM`
* `AVG`
* aliases using `AS`
* `INNER JOIN`
* `LEFT JOIN`
* conditions inside `ON`
* `COALESCE`
* `HAVING`
* query parameters using `?`
* `strftime`
* `CASE WHEN`
* subqueries

Important distinctions:

```text
COUNT(*)
→ counts rows

SUM(quantity)
→ counts total units sold

SUM(line_total)
→ calculates product revenue

SUM(payments.amount)
→ calculates paid payment revenue
```

```text
WHERE
→ filters rows before grouping
```

```text
HAVING
→ filters groups after aggregation
```

---

# Export Concepts Already Practiced

Sprint 7 covered:

* `pathlib.Path`
* directory creation
* path joining
* `DataFrame.to_csv()`
* `DataFrame.to_excel()`
* `pd.ExcelWriter`
* multiple sheets in one workbook
* `index=False`
* file overwriting
* Excel dependencies
* DataFrame type hints
* reusing one DataFrame for multiple outputs
* separating display from persistence

---

# Matplotlib Concepts Already Practiced

Sprint 8 covered:

* `matplotlib.pyplot`
* Figure and Axes objects
* object-oriented Matplotlib syntax
* `plt.subplots()`
* `figsize`
* `ax.bar()`
* `ax.barh()`
* `ax.plot()`
* titles and axis labels
* tick-label rotation
* `ax.invert_yaxis()`
* `ax.bar_label()`
* marker points
* `fig.tight_layout()`
* `fig.savefig()`
* `plt.close(fig)`

Main model:

```text
Figure
→ complete image or canvas

Axes
→ one chart inside the Figure
```

Object responsibilities:

```text
ax
→ plots data and controls chart content

fig
→ controls layout and saves the image

plt
→ creates and closes figures
```

---

# Important Architecture Decisions

* `main.py` controls the full workflow.
* Analytics functions remain read-only.
* Display, export, and chart logic remain in separate modules.
* Analytics functions return DataFrames.
* Export and chart functions receive DataFrames.
* Chart functions do not rerun SQL queries.
* Existing DataFrames are reused across output destinations.
* All generated outputs are stored inside `reports/`.
* Only meaningful portfolio charts are created.
* The project should not create a visualization for every analytics query.
* The current full-refresh strategy remains appropriate for this project stage.

---

# Completed Sprints

✅ Sprint 1 — Project Setup and Raw Data Design

✅ Sprint 2 — Extract

✅ Sprint 3 — Transform

✅ Sprint 4 — Validation

✅ Sprint 5 — Load to SQLite

✅ Sprint 6 — SQL Analytics and Reporting Architecture

✅ Sprint 7 — Reports and Exports

✅ Sprint 8 — Charts and Visualization

---

# Next Sprint

## Sprint 9 — Logging and Error Handling

Main goal:

Make pipeline execution easier to understand, debug, and maintain.

Expected topics:

* Python’s `logging` module
* logger objects
* log messages
* log levels
* `DEBUG`
* `INFO`
* `WARNING`
* `ERROR`
* `CRITICAL`
* logging pipeline start and finish
* logging validation failures
* logging row counts
* logging generated outputs
* exception handling
* catching specific exceptions
* avoiding overly broad `except Exception`
* preserving useful error information
* cleanup and resource safety

Possible flow:

```text
Pipeline starts
→ INFO log

Extraction / transformation / validation
→ progress and row-count logs

Validation fails
→ WARNING or ERROR log

Database or file operation fails
→ exception is logged

Pipeline succeeds
→ completion log
```

Before implementation:

1. explain why logging exists
2. teach the difference between `print()` and logging
3. explain each log level
4. teach the exact syntax
5. show a small unrelated example
6. explain execution flow
7. explain common mistakes
8. only then assign the first project task

---

# Final Planned Sprint

## Sprint 10 — Testing and Portfolio Polish

Planned tests:

* transformation behavior
* validation rules
* database loading
* analytics results
* export output
* chart output

Portfolio work:

* improve README
* document architecture
* add setup instructions
* add run commands
* add sample outputs
* include chart screenshots
* explain important engineering decisions
* clean repository files
* final GitHub review

---

# Later Advanced Topics

After this project:

* incremental loading
* upserts
* deduplication
* database transactions
* foreign-key enforcement
* fact and dimension tables
* star schemas
* PostgreSQL
* Docker
* workflow orchestration
* Airflow
* cloud data platforms

These should not be added prematurely.

---

# Learning Workflow

The main goal is learning, not producing many functions.

For each new concept:

1. Explain what it means.
2. Explain why it exists.
3. Teach the exact syntax.
4. Explain the execution flow.
5. Show a small unrelated example.
6. Explain common mistakes.
7. Assign one focused project task.
8. Let the user write the code.
9. Review only important issues.
10. Continue at an efficient pace.

```
```
