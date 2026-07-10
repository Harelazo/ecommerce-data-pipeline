# PROJECT_STATE.md

## Project Name

E-commerce Orders Data Pipeline / Mini Data Warehouse

## Project Goal

Build a practical Data Engineering project that processes raw e-commerce order data into clean, validated, structured data.

Final target pipeline:

Raw CSV files
→ Extract
→ Transform
→ Validate
→ Load into SQLite
→ Build analytics tables
→ Generate reports / charts / exports

The project should demonstrate Data Engineering thinking, not just Python scripting.

## Current Status

The project currently has a working basic pipeline up to the validation layer.

Current implemented flow:

Raw CSV files
→ Extract
→ Transform
→ Validate

SQLite loading has not started yet.

## Current Folder Structure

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
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── extract.py
│   ├── transform.py
│   └── validate.py
│
├── requirements.txt
├── README.md
├── DAILY_REPORT.md
└── PROJECT_STATE.md

Folders not created yet because we create files/folders only when needed:

data/
reports/
export_reports/
database.py
load.py
analytics.py
charts.py
export.py
tests/
Raw Data Model
customers.csv

Represents customers.

Columns:

customer_id
first_name
last_name
email
city
signup_date

Primary ID:

customer_id
products.csv

Represents products sold by the store.

Columns:

product_id
product_name
category
price

Primary ID:

product_id
orders.csv

Represents orders created by customers.

Columns:

order_id
customer_id
order_date
order_status

Primary ID:

order_id

Relationship:

orders.customer_id → customers.customer_id
order_items.csv

Represents the products inside each order.

Columns:

order_item_id
order_id
product_id
quantity
unit_price

Primary ID:

order_item_id

Relationships:

order_items.order_id → orders.order_id
order_items.product_id → products.product_id

Transform adds:

line_total = quantity * unit_price
payments.csv

Represents payments for orders.

Columns:

payment_id
order_id
payment_date
payment_method
payment_status
amount

Primary ID:

payment_id

Relationship:

payments.order_id → orders.order_id
Current Code Responsibilities
src/extract.py

Responsible only for reading raw files.

Current function:

csv_to_df(file_path: str) -> pd.DataFrame

Important principle:

Extract should not clean, validate, or analyze data.
It only reads raw input into Python.

src/transform.py

Responsible for cleaning and standardizing raw DataFrames.

Current functions:

clean_customers(customers_df)
clean_products(products_df)
clean_orders(orders_df)
clean_order_items(order_items_df)
clean_payments(payments_df)

Current cleaning logic includes:

df.copy()
stripping extra spaces from text values
lowercasing emails, statuses, and methods
converting dates with pd.to_datetime(..., errors="coerce")
converting numeric columns with pd.to_numeric(..., errors="coerce")
calculating line_total in order_items

Important principle:

Transform changes the data into a cleaner and more consistent format.

src/validate.py

Responsible for checking data quality.

Current functions:

check_missing_values(df, table_name)
check_duplicate_ids(df, table_name, id_column)
check_invalid_foreign_keys(df, table_name, fk_column, reference_df, reference_column)
run_basic_validations(customers_df, products_df, orders_df, order_items_df, payments_df)

Current validation checks:

Missing values
Duplicate IDs
Invalid foreign keys

Important principle:

Validation does not fix the data.
It reports problems so the pipeline can decide what to do.

src/main.py

Responsible for orchestration.

Current responsibility:

Load CSV files using csv_to_df.
Clean them using clean_* functions.
Run run_basic_validations.
Print either:
validation passed / no issues found
or a validation report

Important principle:

main.py should control the order of steps, not contain the detailed logic.

Current Sprint Status
Sprint 1 — Project Setup + Raw Data Design: Done
Sprint 2 — Extract Raw CSV Files: Done
Sprint 3 — Clean + Transform Data: Done basic version
Sprint 4 — Data Validation: Done basic version
Sprint 5 — Load to SQLite: Next
Next Sprint
Sprint 5 — Load to SQLite

Goal:

Take the clean validated DataFrames and load them into a SQLite database.

Expected new files / folders, only when needed:

data/
└── ecommerce.db

src/
├── database.py
└── load.py

Before implementation, explain:

Why CSV files are not enough.
Why DataFrames are temporary.
Why databases are used in pipelines.
What the Load step means in ETL.
What belongs in database.py.
What belongs in load.py.
Whether to create tables manually with SQL or use Pandas to_sql.
User Learning Preferences

The user prefers learning by    understanding first, then implementing.

Important workflow:

Explain the concept.
Explain why it matters in the project.
Show a simple example outside the project.
Give a small project task.
Do not give code hints that almost solve the function.
Let the user write the code.
Review only important issues.

The user wants the assistant to act like a Tech Lead and teacher.

Do not rush through the project just to complete more functions.

The user wants more big-picture explanation of how each step fits into the full pipeline.