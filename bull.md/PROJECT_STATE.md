# PROJECT_STATE.md

# Project Name

E-commerce Orders Data Pipeline / Mini Data Warehouse

---

# Project Goal

Build a practical Data Engineering portfolio project that processes raw e-commerce data into a clean, validated, persistent relational database and then produces useful analytics and reports.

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
```

The project should demonstrate:

* ETL pipeline design
* data cleaning
* validation
* relational database loading
* SQL analytics
* modular architecture
* report generation
* maintainable Python code
* professional GitHub presentation

---

# Current Status

**Sprint 6 completed.**

The project now has a complete ETL pipeline and a working SQL analytics layer.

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
→ Display Selected Reports
```

The database can be rebuilt repeatedly using the current full-refresh strategy.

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
├── ETL orchestration
├── run_pipeline()
└── show_analytics_summary()

reports.py
├── selects which reports to show
├── calls analytics functions
└── sends DataFrames to display.py

analytics.py
├── contains SQL queries
├── connects to SQLite
└── returns Pandas DataFrames

display.py
└── formats and prints DataFrames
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
    └── display.py
```

Important rule:

```text
Other modules should not import from main.py.
```

`main.py` should remain the application coordinator rather than becoming a large collection of report calls and business logic.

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

Important derived field:

```text
line_total = quantity × unit_price
```

The raw `order_items.csv` does not contain `line_total`, but the transformed DataFrame and SQLite table do.

---

## `validate.py`

Checks data quality before loading.

Current validation:

* missing values
* duplicate primary IDs
* invalid foreign keys

Main orchestration function:

* `run_basic_validations()`

The validation layer reports issues but does not modify the data.

---

## `database.py`

Responsible for SQLite infrastructure.

Current responsibilities:

* create database connections
* create all database tables
* clear existing table rows
* initialize the database

Current connection function:

```python
def create_connection() -> sqlite3.Connection:
    return sqlite3.connect("data/ecommerce.db")
```

The database path is currently centralized and hardcoded.

This is acceptable for the current project stage. Configuration and temporary test databases may be introduced later.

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
* do not modify the database

---

## `display.py`

Responsible for terminal presentation.

Current function:

* `print_dataframe()`

Responsibilities:

* print report titles
* handle empty DataFrames
* format results with `tabulate`
* keep terminal formatting out of analytics and orchestration code

---

## `reports.py`

Responsible for selecting which analytics results are presented.

Current function:

* `show_analytics_summary()`

Currently displays:

* orders by status
* revenue by category
* best-selling products

Only analytics functions actually used by this module should be imported.

Future responsibility may include coordinating exports, but file persistence should probably be handled by a separate export module.

---

## `main.py`

Controls application flow.

Current high-level structure:

```python
def run_pipeline() -> bool:
    ...
```

`run_pipeline()`:

* extracts all datasets
* transforms all datasets
* runs validation
* initializes the database
* clears old data
* loads clean data
* returns `True` on success
* returns `False` when validation fails

Target entry-point structure:

```python
def main() -> None:
    pipeline_succeeded = run_pipeline()

    if pipeline_succeeded:
        show_analytics_summary()


if __name__ == "__main__":
    main()
```

If the `main()` wrapper was not yet added, it should be confirmed at the beginning of the next session.

---

# Database Schema

Current tables:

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

Current database schema defines `NOT NULL` constraints for required fields.

Foreign-key relationships are currently validated in Python before loading.

---

# Main Relationships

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

Important multi-table analytics chain:

```text
customers
→ orders
→ payments
```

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
* aliases with `AS`
* `INNER JOIN`
* `LEFT JOIN`
* conditions inside `ON`
* `COALESCE`
* `HAVING`
* query parameters using `?`
* `strftime`
* `CASE WHEN`
* subqueries

Important lessons:

```text
COUNT(*)          → counts rows
SUM(quantity)     → counts units sold
SUM(line_total)   → calculates revenue
AVG(amount)       → calculates an average value
```

```text
WHERE
→ filters rows before grouping
```

```text
HAVING
→ filters groups after aggregation
```

```text
Condition inside LEFT JOIN ... ON
→ controls which right-side rows may join
→ preserves unmatched left-side rows
```

```text
Condition in WHERE after a LEFT JOIN
→ may remove unmatched left-side rows
```

```text
COALESCE(value, 0)
→ replaces NULL with zero
```

Parameterized SQL example:

```python
pd.read_sql_query(
    query,
    connection,
    params=(minimum_spending,),
)
```

A one-item tuple requires the trailing comma.

---

# Important Business and Query Decisions

## Revenue by category

Uses:

```sql
SUM(order_items.line_total)
```

Not:

```sql
SUM(order_items.unit_price)
```

because revenue must include quantity.

---

## Best-selling products

Uses:

```sql
SUM(order_items.quantity)
```

This answers:

```text
How many units were sold?
```

It does not merely count how many rows mention the product.

---

## Customer spending

Paid spending uses:

```text
customers
→ orders
→ payments
```

Customers without paid payments are preserved using:

```sql
LEFT JOIN
```

and:

```sql
COALESCE(SUM(payments.amount), 0)
```

The paid-payment condition belongs inside the payment join when all customers must remain visible.

---

## Monthly revenue

Uses:

```sql
strftime('%Y-%m', payment_date)
```

This changes granularity from:

```text
one row per payment
```

to:

```text
one row per month
```

---

## Order size classification

Uses:

```sql
CASE
    WHEN SUM(line_total) >= 1000 THEN 'large'
    WHEN SUM(line_total) >= 300 THEN 'medium'
    ELSE 'small'
END
```

Conditions must be ordered from the highest threshold downward.

The order-size summary uses a subquery:

```text
Inner query
→ creates one classified row per order

Outer query
→ counts orders in each size category
```

---

# Completed Sprints

✅ Sprint 1 — Project Setup and Raw Data Design

✅ Sprint 2 — Extract

✅ Sprint 3 — Transform

✅ Sprint 4 — Validation

✅ Sprint 5 — Load to SQLite

✅ Sprint 6 — SQL Analytics and Reporting Architecture

---

# Next Sprint

## Sprint 7 — Reports and Exports

Main goal:

Persist analytics results as professional files that can be included in the portfolio repository.

Target flow:

```text
SQLite
→ analytics.py
→ DataFrames
→ export layer
→ CSV / Excel files
```

Expected topics:

* report output folder
* file paths
* `DataFrame.to_csv()`
* `DataFrame.to_excel()`
* Excel writer usage
* multiple sheets in one workbook
* export naming
* index handling
* overwriting files
* separating terminal display from file persistence
* avoiding duplicated analytics queries
* selecting useful portfolio reports

Possible new module:

```text
src/export.py
```

Possible output structure:

```text
reports/
├── orders_by_status.csv
├── revenue_by_category.csv
├── best_selling_products.csv
└── ecommerce_analytics.xlsx
```

Architecture decision to preserve:

```text
analytics.py
→ produces DataFrames

display.py
→ prints DataFrames

export.py
→ saves DataFrames

reports.py
→ coordinates which reports are displayed or exported

main.py
→ controls the workflow
```

---

# Future Planned Sprints

## Sprint 8 — Charts

Possible outputs:

* revenue by category
* best-selling products
* orders by status
* monthly revenue
* customer spending

Charts should be generated from analytics DataFrames, not directly from raw CSV files.

---

## Sprint 9 — Logging and Error Handling

Planned topics:

* Python `logging`
* pipeline start and finish logs
* row counts
* validation failure logs
* database exceptions
* export errors
* connection cleanup
* replacing basic success messages where appropriate

---

## Sprint 10 — Testing and Portfolio Polish

Planned tests:

* transformation behavior
* validation rules
* database loading
* analytics results
* export output

Portfolio polish:

* README architecture section
* setup and run instructions
* sample output
* screenshots
* project explanation
* final repository cleanup

---

# Later Advanced Topics

After the current project is complete:

* incremental loading
* upserts
* deduplication
* database transactions
* stronger foreign-key constraints
* fact and dimension tables
* star schema
* PostgreSQL
* Docker
* orchestration tools
* Airflow
* cloud data platforms

These topics should not be added prematurely if they slow down learning progress or create unnecessary complexity.

---

# Learning Workflow

The central goal is learning, not producing many functions.

For each new concept:

1. Explain what the concept means.
2. Explain why it exists.
3. Teach the exact SQL or Python syntax.
4. Explain each important clause or argument.
5. Show a small unrelated example.
6. Explain the logical execution order.
7. Cover common mistakes.
8. Only then assign a focused project implementation.
9. Review only important issues.
10. Continue at a good pace.

Do not assume unfamiliar syntax is already known.

Do not provide project code that nearly solves the assigned task unless explicitly requested.
