# E-commerce Orders Data Pipeline

A modular Python data pipeline that extracts raw e-commerce data from CSV files, cleans and validates it, loads it into a relational SQLite database, and generates SQL analytics, reports, Excel exports, and charts.

The project demonstrates practical Data Engineering concepts including ETL pipeline design, relational data modeling, data-quality validation, SQL analytics, automated testing, logging, error handling, and reproducible report generation.

---

## Project Overview

The pipeline processes five related e-commerce datasets:

* Customers
* Products
* Orders
* Order items
* Payments

The raw data is extracted from CSV files and transformed with Pandas. Data-quality checks are performed before the records are loaded into SQLite.

After loading, SQL queries generate business analytics that are displayed in the terminal and exported as CSV files, an Excel workbook, and PNG charts.

---

## Pipeline Flow

```text
Raw CSV files
        ↓
Extract
        ↓
Transform
        ↓
Validate
        ↓
Load into SQLite
        ↓
SQL Analytics
        ↓
Reports and Exports
        ↓
Charts
```

The application also includes structured logging, focused exception handling, and automated tests for the most important pipeline behavior.

---

## Key Features

* Modular ETL pipeline architecture
* CSV extraction with missing-file handling
* Pandas-based cleaning and type conversion
* Missing-value, duplicate-ID, and foreign-key validation
* Relational SQLite database with five connected tables
* Full-refresh database loading
* SQL joins, aggregations, filtering, subqueries, and `CASE` expressions
* Parameterized SQL queries
* Terminal analytics reports
* CSV report exports
* Multi-sheet Excel workbook generation
* Matplotlib chart generation
* Structured application logging
* Focused error handling
* Unit and integration tests
* Temporary SQLite databases for isolated testing
* Temporary output directories for export and chart tests

---

## Project Architecture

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

### Module responsibilities

| Module         | Responsibility                                                        |
| -------------- | --------------------------------------------------------------------- |
| `main.py`      | Coordinates the complete pipeline and report-generation flow          |
| `extract.py`   | Reads raw CSV files into Pandas DataFrames                            |
| `transform.py` | Cleans values, converts data types, and calculates derived columns    |
| `validate.py`  | Detects missing values, duplicate IDs, and invalid relationships      |
| `database.py`  | Creates SQLite connections, tables, and database initialization logic |
| `load.py`      | Loads validated DataFrames into SQLite                                |
| `analytics.py` | Executes read-only SQL analytics and returns DataFrames               |
| `reports.py`   | Coordinates analytics display, exports, and chart creation            |
| `display.py`   | Formats DataFrames for terminal output                                |
| `export.py`    | Generates CSV and Excel reports                                       |
| `charts.py`    | Generates and saves Matplotlib charts                                 |

`main.py` acts as the top-level coordinator. Lower-level modules remain independent of the application entry point and focus on one responsibility.

---

## Repository Structure

```text
ecommerce_data_pipeline/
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
│   ├── main.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── database.py
│   ├── load.py
│   ├── analytics.py
│   ├── reports.py
│   ├── display.py
│   ├── export.py
│   └── charts.py
│
├── tests/
│   ├── conftest.py
│   ├── test_transform.py
│   ├── test_validate.py
│   ├── test_database.py
│   ├── test_export.py
│   ├── test_charts.py
│   └── test_main.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Database Schema

The SQLite database contains five related tables.

### `customers`

```text
customer_id
first_name
last_name
email
city
signup_date
```

### `products`

```text
product_id
product_name
category
price
```

### `orders`

```text
order_id
customer_id
order_date
order_status
```

### `order_items`

```text
order_item_id
order_id
product_id
quantity
unit_price
line_total
```

### `payments`

```text
payment_id
order_id
payment_date
payment_method
payment_status
amount
```

### Relationships

```text
customers.customer_id
→ orders.customer_id

orders.order_id
→ order_items.order_id

products.product_id
→ order_items.product_id

orders.order_id
→ payments.order_id
```

The pipeline validates these relationships before loading data into the database.

---

## Data Transformation

The transformation stage prepares raw CSV values before validation and loading.

Current transformations include:

* Removing surrounding whitespace
* Normalizing relevant text columns
* Converting customer emails to lowercase
* Converting numeric columns with safe coercion
* Converting date columns into Pandas datetime values
* Converting invalid numeric values to `NaN`
* Converting invalid date values to `NaT`
* Calculating order-item totals

```text
line_total = quantity × unit_price
```

Transformation functions only prepare DataFrames. They do not read files, write to the database, generate reports, or create charts.

---

## Data Validation

Validation runs before the SQLite loading stage.

The pipeline checks for:

* Missing values
* Duplicate primary-key values
* Invalid foreign-key references

The relationships checked include:

```text
orders.customer_id
→ customers.customer_id

order_items.order_id
→ orders.order_id

order_items.product_id
→ products.product_id

payments.order_id
→ orders.order_id
```

If validation problems are found, the pipeline displays the validation report and stops before modifying the database.

---

## SQL Analytics

The project includes analytics for several business areas.

### Sales analytics

* Total paid revenue
* Revenue by product category
* Revenue by payment method
* Average order value
* Monthly revenue

### Customer analytics

* Customer order totals
* Spending for all customers
* High-value customers above a configurable threshold
* Customers without successful payments

### Product and order analytics

* Best-selling products
* Orders by status
* Individual order-value calculations
* Order-size classification
* Order-size summary

The analytics demonstrate SQL concepts including:

* `JOIN`
* `LEFT JOIN`
* `WHERE`
* `GROUP BY`
* `HAVING`
* `COUNT`
* `SUM`
* `AVG`
* `ORDER BY`
* `COALESCE`
* `CASE`
* Nested queries
* Parameterized queries
* Date grouping with `strftime`

Analytics functions are read-only and return Pandas DataFrames. They do not print, export, or modify database data.

---

## Generated Outputs

Running the application generates reports inside the `reports/` directory.

### CSV reports

```text
reports/orders_by_status.csv
reports/revenue_by_category.csv
reports/best_selling_products.csv
```

### Excel workbook

```text
reports/ecommerce_analytics.xlsx
```

The workbook contains these worksheets:

* Orders by status
* Revenue by category
* Best selling products

### PNG charts

```text
reports/revenue_by_category.png
reports/best_selling_products.png
reports/monthly_revenue.png
```

The analytics are also displayed in a formatted terminal view.

---

## Technologies

* Python
* Pandas
* SQLite
* SQL
* Matplotlib
* OpenPyXL
* Tabulate
* Pytest
* Git and GitHub

---

## Setup

### 1. Clone the repository

```bash
git clone <git@github.com:Harelazo/ecommerce-data-pipeline.git>
cd ecommerce_data_pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 4. Install the dependencies

```bash
python -m pip install -r requirements.txt
```

---

## Running the Pipeline

Run the application from the project root:

```bash
python -m src.main
```

The application will:

1. Read the five source CSV files.
2. Clean and prepare the datasets.
3. Run data-quality validations.
4. Initialize the SQLite database.
5. clear the existing database records.
6. Load the latest validated data.
7. Execute SQL analytics.
8. Display reports in the terminal.
9. Generate CSV, Excel, and PNG outputs.

The generated SQLite database is stored at:

```text
data/ecommerce.db
```

The generated reports are stored under:

```text
reports/
```

---

## Running the Tests

Run the complete test suite from the project root:

```bash
python -m pytest -v
```

The suite includes focused unit tests and small integration tests.

Important tested behavior includes:

* Data transformations
* Missing-value validation
* Duplicate-ID validation
* Foreign-key validation
* Validation coordination
* SQLite schema initialization
* DataFrame-to-SQLite loading
* SQL joins and aggregations
* Paid-payment filtering
* Parameterized high-value-customer queries
* CSV exports
* Excel workbook generation
* PNG chart generation
* Missing-source-file handling
* Validation failure behavior
* SQLite failure behavior
* Successful pipeline operation order

### Test isolation

Tests never modify the production database:

```text
data/ecommerce.db
```

Database and SQL analytics tests create temporary SQLite databases using Pytest fixtures.

Export and chart tests use temporary working directories, so they do not overwrite the real files under `reports/`.

This allows the test suite to run repeatedly without depending on or damaging production artifacts.

---

## Logging and Error Handling

Logging is configured centrally by the application entry point.

Logs include:

* Timestamp
* Log level
* Module name
* Message

The project uses focused exception boundaries rather than broadly catching every possible error.

Handled failures include:

* Missing source CSV files
* SQLite initialization or loading failures
* CSV, Excel, and chart output failures
* SQL analytics failures

Pipeline execution stops safely when extraction, validation, or database loading fails.

Report generation only starts after the pipeline completes successfully.

---

## Engineering Decisions

### Modular architecture

Each module has one primary responsibility. This keeps extraction, transformation, validation, loading, analytics, and presentation logic separate and easier to test.

### Validation before loading

Data-quality checks run before database loading so known invalid data does not replace the current database content.

### Full-refresh loading

The current pipeline uses a full-refresh strategy:

```text
initialize tables
→ clear existing records
→ load the latest validated datasets
```

This design is simple and appropriate for the current project size, but it is less efficient than incremental loading for large production datasets.

### Analytics return DataFrames

SQL analytics functions return Pandas DataFrames instead of printing or exporting directly.

This allows the same analytical results to be reused for:

* Terminal display
* CSV exports
* Excel worksheets
* Charts
* Automated tests

### Isolated testing

Database tests use real SQLite behavior with temporary database files.

Coordinator tests replace external dependencies with controlled fake functions so they can verify pipeline decisions and operation order independently.

### Artifact-based chart testing

Chart tests verify that valid, non-empty PNG files are created.

They do not compare exact pixels because rendering can vary between operating systems, fonts, and Matplotlib versions.

---

## Current Limitations

* SQLite is used instead of a production database such as PostgreSQL.
* Loading uses a full refresh rather than incremental processing.
* The complete database refresh is not executed as one atomic transaction.
* SQLite foreign-key enforcement is not currently the main validation mechanism.
* The project uses a relatively small local sample dataset.
* The pipeline is executed manually rather than through an orchestrator.
* The application is not currently packaged with Docker.
* No automated CI workflow is currently configured.

---

## Future Improvements

Potential future improvements include:

* Incremental loading
* Upsert and deduplication logic
* Atomic database transactions and rollback
* SQLite foreign-key constraint enforcement
* Migration to PostgreSQL
* Docker support
* Airflow orchestration and scheduling
* Larger external datasets
* GitHub Actions for automated testing
* Configuration through environment variables
