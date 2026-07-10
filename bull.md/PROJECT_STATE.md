# PROJECT_STATE.md

# Project Name

E-commerce Orders Data Pipeline / Mini Data Warehouse

---

# Project Goal

Build a practical Data Engineering project that processes raw e-commerce data into a clean, validated, persistent relational database that can later be queried for analytics and reporting.

Final pipeline target:

```text
Raw CSV
→ Extract
→ Transform
→ Validate
→ Load into SQLite
→ SQL Analytics
→ Reports / Charts / Exports
```

---

# Current Status

**Sprint 5 completed.**

The project now has a complete working ETL pipeline.

Current pipeline:

```text
Raw CSV
→ Extract
→ Transform
→ Validate
→ Initialize SQLite
→ Clear Existing Data
→ Load Data into SQLite
```

The SQLite database is populated successfully and the pipeline can be executed repeatedly.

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
│   └── load.py
│
├── requirements.txt
├── README.md
├── DAILY_REPORT.md
└── PROJECT_STATE.md
```

---

# Module Responsibilities

## extract.py

Reads raw CSV files into Pandas DataFrames.

Current function:

- `csv_to_df()`

---

## transform.py

Cleans and standardizes raw data.

Current responsibilities:

- trim whitespace
- lowercase text fields
- convert numeric values
- convert dates
- calculate `line_total`

---

## validate.py

Checks data quality.

Current validation:

- missing values
- duplicate IDs
- invalid foreign keys

Produces a validation report without modifying the data.

---

## database.py

Responsible for database infrastructure.

Current responsibilities:

- create SQLite connection
- create all database tables
- clear existing table data
- initialize database

---

## load.py

Responsible for loading clean DataFrames into SQLite.

Current functions:

- `load_customers()`
- `load_products()`
- `load_orders()`
- `load_order_items()`
- `load_payments()`

Uses:

```python
DataFrame.to_sql(...)
```

---

## main.py

Pipeline orchestration.

Current flow:

```text
Extract
↓
Transform
↓
Validate

If validation passes:

Initialize Database
↓
Clear Tables
↓
Load Data
```

---

# Database Schema

Current tables:

- customers
- products
- orders
- order_items
- payments

Primary keys are implemented for every table.

Database initialization uses:

- `CREATE TABLE IF NOT EXISTS`

Current load strategy:

- delete existing rows
- reload current clean dataset

---

# Completed Sprints

✅ Sprint 1 — Project Setup & Raw Data Design

✅ Sprint 2 — Extract

✅ Sprint 3 — Transform

✅ Sprint 4 — Validation

✅ Sprint 5 — Load to SQLite

---

# Next Sprint

## Sprint 6 — SQL Analytics

Goal:

Use SQL to query the populated SQLite database and generate business insights.

Topics planned:

- SELECT
- WHERE
- ORDER BY
- GROUP BY
- Aggregate Functions
- JOIN

Example analyses:

- Revenue by category
- Orders by status
- Customer order totals
- Best-selling products
- Average order value
- Payment summaries