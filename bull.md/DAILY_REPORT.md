# DAILY_REPORT.md

## Date
2026-07-10

## Project
Project 2 — E-commerce Orders Data Pipeline

## Session Summary

Started Project 2 and built the first working version of the pipeline.

Current pipeline:

Raw CSV files
→ Extract
→ Transform
→ Validate

The main goal of this session was not only to write code, but to begin understanding how a Data Engineering pipeline is structured.

## What We Completed

### 1. Raw Data Design

Created raw sample CSV files for a small e-commerce business:

- customers.csv
- products.csv
- orders.csv
- order_items.csv
- payments.csv

Understood the basic business meaning of each file:

- customers = who buys
- products = what is sold
- orders = orders created by customers
- order_items = products inside each order
- payments = payment records for orders

Also discussed relationships between tables:

- orders.customer_id → customers.customer_id
- order_items.order_id → orders.order_id
- order_items.product_id → products.product_id
- payments.order_id → orders.order_id

### 2. Extract Layer

Created `src/extract.py`.

Current function:

- `csv_to_df(file_path)`

Purpose:

Read a CSV file into a Pandas DataFrame.

Learned:

- CSV files are raw input.
- DataFrames let us work with the data inside Python.
- Extract should only read data, not clean it or validate it.

### 3. Transform Layer

Created `src/transform.py`.

Current functions:

- `clean_customers`
- `clean_products`
- `clean_orders`
- `clean_order_items`
- `clean_payments`

Transform currently handles:

- copying the original DataFrame before changing it
- stripping extra spaces from strings
- converting emails/statuses to lowercase
- converting date columns with `pd.to_datetime`
- converting numeric columns with `pd.to_numeric`
- creating `line_total = quantity * unit_price`

Important concept:

Transform changes raw data into clean, consistent data.

### 4. Validation Layer

Created `src/validate.py`.

Current functions:

- `check_missing_values`
- `check_duplicate_ids`
- `check_invalid_foreign_keys`
- `run_basic_validations`

Validation currently checks:

- missing values
- duplicate IDs
- invalid relationships between tables

Important concept:

Validation does not clean the data.  
Validation checks whether the data is reliable and reports problems.

### 5. Main Pipeline

Updated `src/main.py` to orchestrate the current flow:

1. Read raw CSV files.
2. Clean each DataFrame.
3. Run basic validations.
4. Print validation result.

Current expected result:

If the sample data is clean, the app should print that validation passed / no issues found.

## Important Issues Solved

- Removed accidental `import this`, which printed “The Zen of Python”.
- Fixed noisy validation output by making `check_missing_values` return only real missing-value issues.
- Understood why `pd.concat` created a huge table full of `nan`/`NaT` when validation reports had different structures.
- Understood that `df.round(2)` can create warnings when the DataFrame includes datetime columns.

## Learning Preferences Confirmed

The user does not want to rush through functions.

For future sessions, use this learning workflow:

1. Explain the big-picture reason for the next step.
2. Explain the Python / Pandas / Data Engineering concept clearly.
3. Show a simple example outside the project.
4. Only then give a small project task.
5. Avoid giving “hints” that basically write the function.
6. Let the user implement.
7. Review only important issues.

The user wants to learn how to think and build similar projects independently, not just finish this project quickly.

## Where We Stopped

We finished the basic versions of:

- Sprint 1 — Raw Data Design
- Sprint 2 — Extract
- Sprint 3 — Transform
- Sprint 4 — Validation

Next step:

Start Sprint 5 — Load to SQLite.

Before writing code, explain:

- why CSV files are not enough
- why DataFrames are temporary
- why a database is useful
- what the Load step means in ETL
- what should go in `database.py`
- what should go in `load.py`