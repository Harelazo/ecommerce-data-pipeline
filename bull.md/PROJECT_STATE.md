# PROJECT_STATE.md

# Project Name

E-commerce Orders Data Pipeline / Mini Data Warehouse

---

# Project Goal

Build a practical Data Engineering portfolio project that processes raw e-commerce data into a clean, validated relational database and produces useful analytics, reports, exports, charts, and operational logs.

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
→ Logging / Error Handling
→ Testing / Portfolio Polish
```

The project should demonstrate:

* ETL pipeline design
* data cleaning
* data validation
* relational database loading
* SQL analytics
* modular architecture
* report generation
* CSV and Excel exports
* data visualization
* logging
* focused error handling
* maintainable Python code
* professional GitHub presentation

---

# Current Status

**Sprint 9 completed.**

The project now includes:

* a complete ETL pipeline
* SQLite persistence
* SQL analytics
* terminal reports
* CSV exports
* a multi-sheet Excel workbook
* saved PNG charts
* expanded sample data
* structured logging
* focused exception handling
* graceful pipeline and reporting failure paths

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
→ Log Execution and Failures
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
├── configures logging
├── coordinates the ETL pipeline
├── stops when extraction, validation, or loading fails
├── starts reporting after a successful load
└── handles high-level reporting failures

reports.py
├── selects reports
├── calls analytics functions
├── logs report preparation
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
├── saves DataFrames as CSV and Excel files
├── logs output success and failure
└── re-raises file-system exceptions

charts.py
├── converts DataFrames into PNG charts
├── logs output success and failure
└── guarantees Figure cleanup using finally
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

1. logs pipeline start
2. reads all raw CSV files
3. cleans and transforms the DataFrames
4. logs prepared row counts
5. stops if a required CSV file is missing
6. runs validation
7. stops if validation issues exist
8. initializes SQLite tables
9. clears existing rows
10. loads all clean DataFrames
11. stops if the SQLite stage fails
12. returns `True` on success
13. returns `False` on handled failure

The application entry point:

```python
def main() -> None:
    pipeline_succeeded = run_pipeline()

    if pipeline_succeeded:
        try:
            show_analytics_summary()
        except OSError:
            ...
        except pd.errors.DatabaseError:
            ...
        else:
            ...
```

Reporting only runs after successful extraction, validation, and loading.

---

# Logging Architecture

Logging is configured once in `main.py`.

Current configuration includes:

```text
timestamp
log level
logger name
message
```

Each module creates its own named logger:

```python
logger = logging.getLogger(__name__)
```

Typical logger names:

```text
__main__
src.extract
src.export
src.charts
src.reports
```

Current log levels:

```text
INFO
→ normal execution and successful milestones

WARNING
→ validation issues

ERROR
→ failed extraction, database, export, chart, or analytics operations
```

User-facing report output still uses:

```python
print_dataframe(...)
```

Logging is used for application execution and diagnostics, not as a replacement for report presentation.

---

# Error-Handling Architecture

Error handling uses focused boundaries instead of one broad `try/except`.

Current handled exception groups:

```text
FileNotFoundError
→ missing required raw CSV file

sqlite3.Error
→ database initialization, clearing, or loading failure

OSError
→ directory creation, CSV export, Excel export, or chart saving failure

pd.errors.DatabaseError
→ failed SQL analytics query through Pandas
```

Broad handling such as:

```python
except Exception:
```

is intentionally avoided.

---

# Module Responsibilities

## `extract.py`

Reads raw CSV files into Pandas DataFrames.

Current function:

* `csv_to_df()`

Current behavior:

```text
pd.read_csv()
→ success log
→ return DataFrame
```

If a required file is missing:

```text
FileNotFoundError
→ log exact path
→ re-raise original exception
→ main.py stops the pipeline
```

The function does not return `None` or an empty replacement DataFrame.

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

Validation failure behavior:

```text
validation issues found
→ WARNING log with issue count
→ formatted validation report
→ pipeline returns False
```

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

The database stage is currently wrapped in a focused `sqlite3.Error` handler in `main.py`.

Current limitation:

```text
clear succeeds
→ some tables load
→ later load fails
```

The database may be left partially loaded because the complete refresh is not yet one transaction.

Atomic refresh and rollback are deferred to later advanced work.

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

Failures raised through `pd.read_sql_query()` are handled at the reporting boundary using:

```python
pd.errors.DatabaseError
```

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

This remains user-facing output and is not replaced by logging.

---

## `export.py`

Responsible for CSV and Excel persistence.

Current functions:

* `export_dataframe_to_csv()`
* `export_reports_to_excel()`

Responsibilities:

* construct output paths
* create the `reports/` directory
* save DataFrames as CSV
* save multiple DataFrames into one Excel workbook
* exclude the Pandas index
* overwrite previous outputs with the latest results
* log successful and failed output operations

Protected export flow:

```text
construct output path
→ create reports directory
→ write output file
```

On `OSError`:

```text
log exact output path and error
→ re-raise original exception
→ main.py stops report generation
```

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

Protected chart output flow:

```text
create reports directory
→ save PNG
```

On `OSError`:

```text
log exact output path and error
→ re-raise original exception
```

Each chart uses:

```python
finally:
    plt.close(fig)
```

This guarantees that the Figure closes whether saving succeeds or fails.

The chart module:

* does not execute SQL
* does not read raw CSV files
* does not control application flow
* does not modify analytics results

---

## `reports.py`

Responsible for selecting and coordinating report outputs.

Current orchestration pattern:

```text
analytics function
→ DataFrame variable
├── log row count
├── terminal display
├── CSV export
├── Excel export
└── chart generation
```

Important rule:

```text
Each analytics query should run once.
```

The returned DataFrame is reused for all required outputs.

Current reporting logs include:

* analytics summary start
* prepared row count for each report
* analytics summary completion

Current selected outputs include:

* orders by status
* revenue by category
* best-selling products
* monthly revenue chart

Unused analytics imports should remain removed from this module.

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

Each chart:

* uses an analytics DataFrame
* saves to `reports/`
* logs successful creation
* closes its Figure in `finally`

---

# Expanded Sample Data

The raw datasets contain approximately 20 rows each:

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

Sprint 9 added:

* file-system exception handling
* complete output paths in logs
* re-raising original exceptions
* coordinator-level report failure handling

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

Sprint 9 added:

* chart save exception handling
* `finally`
* guaranteed Figure cleanup
* chart output logging

---

# Logging and Error-Handling Concepts Already Practiced

Sprint 9 covered:

* why logging exists
* difference between `print()` and logging
* `DEBUG`
* `INFO`
* `WARNING`
* `ERROR`
* `CRITICAL`
* `logging.basicConfig()`
* logging format placeholders
* `logging.getLogger(__name__)`
* `%s` and `%d` logging arguments
* exception propagation
* focused `try/except` boundaries
* `else`
* `finally`
* `logger.error()`
* `logger.exception()`
* re-raising with `raise`
* catching specific exception classes
* avoiding `except Exception`
* avoiding duplicate tracebacks
* preserving return contracts
* logging useful metadata instead of complete DataFrames
* separating detailed lower-level errors from high-level coordinator logs

---

# Important Architecture Decisions

* `main.py` controls the full workflow.
* Logging is configured once in `main.py`.
* Modules create named loggers using `__name__`.
* Analytics functions remain read-only.
* Display, export, and chart logic remain separate.
* Analytics functions return DataFrames.
* Export and chart functions receive DataFrames.
* Chart functions do not rerun SQL queries.
* Existing DataFrames are reused across outputs.
* User-facing reports still use `print_dataframe()`.
* Required source-file failures stop the pipeline.
* Validation failures stop database loading.
* Database failures stop reporting.
* Output failures are logged close to the file operation.
* High-level report failures are handled in `main.py`.
* Matplotlib Figures always close in `finally`.
* Broad exception handling is avoided.
* All generated outputs remain inside `reports/`.
* Only meaningful portfolio charts are created.
* The current full-refresh strategy remains appropriate for this stage.
* Atomic database transactions are postponed to later advanced work.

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

✅ Sprint 9 — Logging and Error Handling

---

# Next Sprint

## Sprint 10 — Testing and Portfolio Polish

Main goal:

Protect important project behavior with focused tests and prepare the repository as a professional portfolio project.

Expected testing topics:

* Pytest test discovery
* Arrange / Act / Assert
* testing transformation behavior
* testing validation rules
* testing database loading
* testing SQL analytics
* testing CSV and Excel outputs
* testing PNG chart creation
* temporary directories
* isolated databases
* avoiding tests that depend on the real project database
* testing behavior rather than implementation details

Expected portfolio work:

* improve `README.md`
* explain the project goal and architecture
* document installation steps
* document virtual-environment setup
* document the run command
* document generated outputs
* include sample charts or screenshots
* explain important engineering decisions
* clean unused imports
* review `requirements.txt`
* review `.gitignore`
* confirm demo data is included
* confirm generated files are handled intentionally
* run a final repository review
* push the completed project to GitHub

Before each testing concept:

1. explain what behavior is being protected
2. explain why the test provides value
3. teach the exact Pytest syntax
4. explain test execution flow
5. show a small unrelated example
6. explain common mistakes
7. assign one focused project test
8. let the user implement it
9. review only important issues

---

# Later Advanced Topics

After this project:

* incremental loading
* upserts
* deduplication
* atomic database transactions
* rollback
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
