# DAILY_REPORT.md

## Date

2026-07-11

## Project

Project 2 — E-commerce Orders Data Pipeline

## Session Summary

Completed Sprint 5 — Load to SQLite.

The project now has a complete working ETL pipeline:

Raw CSV files  
→ Extract  
→ Transform  
→ Validate  
→ Initialize SQLite  
→ Clear previous data  
→ Load clean data into database

## What We Completed

### 1. SQLite Database Layer

Created:

- `src/database.py`
- `data/ecommerce.db`

Added database connection logic with:

- `create_connection(file_path)`

Created all five SQLite tables:

- `customers`
- `products`
- `orders`
- `order_items`
- `payments`

Used:

- `CREATE TABLE IF NOT EXISTS`
- `PRIMARY KEY`
- `NOT NULL`
- SQLite types such as `INTEGER`, `TEXT`, and `REAL`

### 2. Database Concepts Learned

Understood the difference between:

- Connection — opens and manages communication with SQLite
- Cursor — executes SQL commands
- SQL — the language understood by the database
- Commit — permanently saves database changes
- Close — releases the database connection

Also understood the difference between:

- `database.py` — creates and manages database structure
- `load.py` — loads clean DataFrames into the database

### 3. Load Layer

Created `src/load.py`.

Added:

- `load_customers`
- `load_products`
- `load_orders`
- `load_order_items`
- `load_payments`

Each function uses Pandas:

```python
DataFrame.to_sql(...)

with:

if_exists="append"
index=False
4. Rerunnable Pipeline

The first repeated run caused:

UNIQUE constraint failed: customers.customer_id

This happened because append tried to insert the same primary keys again.

Added:

clear_all_tables()

It deletes existing rows before loading the current clean dataset.

Deletion order:

payments
order_items
orders
products
customers

Used cursor.executescript() because multiple SQL statements were executed together.

5. Main Pipeline

Updated src/main.py.

Current successful flow:

Extract CSV files.
Transform each DataFrame.
Run validation.
If validation fails, print the report.
If validation passes:
initialize the database
clear existing rows
load all five DataFrames
print success message

Current successful output:

Validation passed: no issues found.
Data loaded successfully
Important Engineering Lessons
A DataFrame is temporary memory; SQLite provides persistent storage.
Each module should have one clear responsibility.
PRIMARY KEY constraints protect the database from duplicate IDs.
A pipeline must define what happens when it runs more than once.
The current load strategy is a full refresh:
delete existing data
reload all current data
This is suitable for the current project, although larger real systems often use incremental loads or upserts.
Current Status

Completed:

Sprint 1 — Project Setup + Raw Data Design
Sprint 2 — Extract
Sprint 3 — Transform
Sprint 4 — Validation
Sprint 5 — Load to SQLite

The project now has a complete end-to-end ETL pipeline.

Next Session

Start Sprint 6 — SQL Analytics.

Main goal:

Query the populated SQLite database and generate business insights.

Expected topics:

SELECT
FROM
WHERE
ORDER BY
GROUP BY
aggregate functions
JOIN

Potential first analyses:

total revenue
orders by status
revenue by category
best-selling products
customer order totals