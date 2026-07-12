````markdown
# DAILY_REPORT.md

## Date

2026-07-12

## Project

Project 2 — E-commerce Orders Data Pipeline

---

## Session Summary

Completed Sprint 8 — Charts and Visualization.

The pipeline now creates visual reports from existing analytics DataFrames.

Current flow:

```text
Raw CSV
→ Extract
→ Transform
→ Validate
→ Load into SQLite
→ SQL Analytics
→ Terminal Reports
→ CSV / Excel Exports
→ PNG Charts
````

---

## What We Completed

### 1. Chart Layer

Created:

```text
src/charts.py
```

Responsibilities:

```text
DataFrame
→ Matplotlib chart
→ saved PNG file
```

The chart layer does not:

* execute SQL queries
* read raw CSV files
* print reports
* control the pipeline

---

### 2. Revenue by Category Chart

Created a vertical bar chart:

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

Added exact revenue labels above the bars using:

```python
bars = ax.bar(...)
ax.bar_label(bars, fmt="$%.0f", padding=3)
```

---

### 3. Best-Selling Products Chart

Created a horizontal bar chart:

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

Used:

```python
ax.invert_yaxis()
```

so the best-selling product appears at the top.

Added exact unit values to the bars.

---

### 4. Monthly Revenue Chart

Created a line chart:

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

Added circular markers to make each monthly observation visible.

---

## Matplotlib Concepts Learned

### Figure and Axes

```python
fig, ax = plt.subplots()
```

```text
Figure
→ complete image and canvas

Axes
→ the individual chart
```

Object responsibilities:

```text
ax
→ plots data and controls chart labels

fig
→ controls layout and saves the image

plt
→ creates and closes figures
```

---

### Chart Types

```text
ax.bar()
→ vertical category comparison

ax.barh()
→ horizontal comparison for long labels

ax.plot()
→ trends and changes over time
```

---

### Chart Lifecycle

```text
Create Figure and Axes
→ plot DataFrame columns
→ add titles and labels
→ adjust layout
→ ensure reports folder exists
→ save the Figure
→ close the Figure
```

Important cleanup:

```python
plt.close(fig)
```

This releases the specific figure from memory after saving.

---

## Report Coordination

Updated `reports.py` to reuse existing DataFrames.

Current pattern:

```text
analytics function
→ DataFrame variable
├── terminal display
├── CSV / Excel export
└── chart generation
```

Each SQL analytics query should still run only once.

`charts.py` receives DataFrames instead of calling analytics functions directly.

---

## Sample Data Expansion

Expanded the five raw CSV datasets to approximately 20 rows each:

```text
customers.csv
products.csv
orders.csv
order_items.csv
payments.csv
```

The larger dataset provides clearer differences and trends in:

* monthly revenue
* revenue by category
* best-selling products
* order statuses
* payment methods
* customer spending
* order-size classifications

Foreign-key relationships and payment/order totals were kept consistent.

Because the pipeline uses a full refresh:

```text
clear existing SQLite rows
→ load expanded raw data
→ regenerate reports and charts
```

---

## Current Generated Outputs

```text
reports/
├── orders_by_status.csv
├── revenue_by_category.csv
├── best_selling_products.csv
├── ecommerce_analytics.xlsx
├── revenue_by_category.png
├── best_selling_products.png
└── monthly_revenue.png
```

---

## Current Status

Completed:

* Sprint 1 — Project Setup and Raw Data Design
* Sprint 2 — Extract
* Sprint 3 — Transform
* Sprint 4 — Validation
* Sprint 5 — Load to SQLite
* Sprint 6 — SQL Analytics
* Sprint 7 — Reports and Exports
* Sprint 8 — Charts and Visualization

The project now has a complete ETL pipeline, SQLite persistence, SQL analytics, terminal reports, CSV and Excel exports, and saved visual reports.

---

## Important Decisions

* Charts are created from analytics DataFrames.
* Chart functions do not run SQL.
* Existing DataFrames are reused across display, exports, and charts.
* Not every analytics function needs a chart.
* Only charts that provide learning or portfolio value should be added.
* All generated outputs remain inside the `reports/` directory.

---

## Next Session

Start Sprint 9 — Logging and Error Handling.

Expected topics:

* why production pipelines use logs
* Python’s `logging` module
* log levels
* replacing important `print()` messages
* pipeline start and completion logs
* validation failure logs
* row-count logging
* exception handling around database and file operations
* avoiding overly broad `try/except` blocks

Before implementation, teach the logging model, log levels, exact syntax, execution flow, and common mistakes using a small unrelated example.

```
```
