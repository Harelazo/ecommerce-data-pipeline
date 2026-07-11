# DAILY_REPORT.md

## Date

2026-07-12

## Project

Project 2 — E-commerce Orders Data Pipeline

---

## Session Summary

Completed Sprint 6 — SQL Analytics and analytics architecture.

The project now has:

```text
Raw CSV
→ Extract
→ Transform
→ Validate
→ Load into SQLite
→ SQL Analytics
→ Terminal Reports
```

The main focus of this session was learning SQL analytics properly and keeping `main.py` from becoming overloaded as the project grows.

---

## What We Completed

### 1. Analytics Layer

Created:

* `src/analytics.py`

Added SQL analytics functions:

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

* connect to SQLite through `create_connection()`
* execute SQL queries
* return Pandas DataFrames
* do not print results directly

---

### 2. SQL Concepts Learned

Practiced:

* `SELECT`
* `WHERE`
* `ORDER BY`
* `GROUP BY`
* `COUNT`
* `SUM`
* `AVG`
* column aliases
* SQL parameters using `?`
* `HAVING`
* `strftime`
* `CASE WHEN`
* subqueries
* `INNER JOIN`
* `LEFT JOIN`
* `COALESCE`

Important lessons:

* `COUNT(*)` counts rows.
* `SUM(quantity)` counts units sold.
* `SUM(line_total)` calculates revenue.
* Analytics queries can change granularity, such as one row per payment becoming one row per month.
* `WHERE` filters rows before grouping.
* `HAVING` filters groups after aggregation.
* Conditions inside `LEFT JOIN ... ON` control which right-side rows join without removing left-side rows.
* Conditions in `WHERE` may remove rows preserved by a `LEFT JOIN`.
* SQL parameters should be passed through `params`, not inserted with f-strings.
* A one-item Python tuple requires a trailing comma:

```python
params=(minimum_spending,)
```

* `CASE WHEN` conditions must be ordered from the most restrictive or highest threshold downward.
* Subqueries allow an outer query to aggregate calculated columns created by an inner query.

---

### 3. Important Query Decisions

Revenue by category uses:

```sql
SUM(order_items.line_total)
```

`line_total` is not present in the raw CSV, but it is calculated in the transform layer and stored in SQLite.

Best-selling products use:

```sql
SUM(order_items.quantity)
```

Customer spending follows the relationship:

```text
customers
→ orders
→ payments
```

Customers without paid payments are preserved with:

```sql
LEFT JOIN
COALESCE(SUM(...), 0)
```

The paid-payment condition belongs inside the payment join when all customers must remain visible.

---

### 4. Database Connection Change

`create_connection()` was changed so the database path is centralized:

```python
def create_connection() -> sqlite3.Connection:
    return sqlite3.connect("data/ecommerce.db")
```

Analytics and load functions now call:

```python
with create_connection() as connection:
```

Current limitation:

* the database path is hardcoded

This is acceptable for now. Configuration and temporary test databases can be introduced later.

---

### 5. Display Layer

Moved `print_dataframe()` out of `main.py`.

Created:

* `src/display.py`

Responsibility:

* format DataFrames with `tabulate`
* handle empty DataFrames
* print titled terminal tables

This avoids importing presentation logic from `main.py`.

---

### 6. Reports Layer

Created:

* `src/reports.py`

Added:

```python
show_analytics_summary()
```

It currently displays:

* orders by status
* revenue by category
* best-selling products

Responsibility split:

```text
analytics.py
→ retrieves and calculates data

display.py
→ formats terminal output

reports.py
→ decides which reports to display

main.py
→ controls application flow
```

Only analytics functions actually used by `reports.py` should be imported there.

---

### 7. Main Orchestration Refactor

Moved the ETL flow into:

```python
run_pipeline() -> bool
```

Behavior:

* returns `True` after successful validation and loading
* returns `False` when validation fails
* prints the validation report on failure

Current execution flow:

```text
run_pipeline()
→ if successful
→ show_analytics_summary()
```

Final recommended structure:

```python
def main() -> None:
    pipeline_succeeded = run_pipeline()

    if pipeline_succeeded:
        show_analytics_summary()


if __name__ == "__main__":
    main()
```

If not already completed, the next session should confirm that the `main()` wrapper was added.

---

## Current Architecture

```text
src/
├── main.py
├── extract.py
├── transform.py
├── validate.py
├── database.py
├── load.py
├── analytics.py
├── display.py
└── reports.py
```

Current dependency direction:

```text
main.py
├── ETL modules
└── reports.py
    ├── analytics.py
    └── display.py
```

Avoid importing from `main.py` into other modules.

---

## Current Status

Completed:

* Sprint 1 — Project Setup and Raw Data Design
* Sprint 2 — Extract
* Sprint 3 — Transform
* Sprint 4 — Validation
* Sprint 5 — Load to SQLite
* Sprint 6 — SQL Analytics

The project now has a working ETL pipeline, populated SQLite database, analytics layer, terminal display layer, and reporting orchestration.

---

## Learning Workflow Reminder

The main goal is learning, not creating many functions quickly.

For every new concept:

1. Explain the concept clearly.
2. Teach the exact SQL and Python syntax.
3. Explain how the query executes conceptually.
4. Show a small unrelated example.
5. Explain common mistakes.
6. Only then give a focused project task.
7. Review only important issues.

Do not assume unfamiliar syntax is already understood.

---

## Next Session

Start Sprint 7 — Reports and Exports.

Main goal:

Turn analytics DataFrames into saved portfolio outputs.

Expected topics:

* report folder structure
* CSV exports
* Excel exports
* file paths
* `DataFrame.to_csv()`
* `DataFrame.to_excel()`
* writing multiple reports
* separating report generation from terminal display
* avoiding duplicated analytics calls
* deciding which reports belong in the final portfolio output

Possible architecture:

```text
SQLite
→ analytics.py
→ DataFrames
→ export.py
→ reports/*.csv
→ reports/*.xlsx
```

Before implementation, teach the Pandas export syntax and the architectural difference between:

```text
displaying a report
```

and:

```text
persisting a report as a file
```

Do not immediately create many export functions without teaching the relevant syntax first.
