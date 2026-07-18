# PROJECT_STATE.md

# Project Name

E-commerce Orders Data Pipeline / Mini Data Warehouse

---

# Project Goal

Build a practical Data Engineering portfolio project that processes raw e-commerce data into a clean, validated relational database and produces analytics, reports, exports, charts, logs, error handling, and automated tests.

Final project flow:

```text
Raw CSV files
→ Extract
→ Transform
→ Validate
→ Load into SQLite
→ SQL Analytics
→ Reports and Exports
→ Charts
→ Logging and Error Handling
→ Automated Testing
→ Portfolio Polish
```

The project is intended to demonstrate:

* ETL pipeline design
* modular Python architecture
* Pandas transformations
* data-quality validation
* relational data modeling
* SQLite loading
* SQL joins and aggregations
* analytical reporting
* CSV and Excel exports
* data visualization
* structured logging
* focused exception handling
* automated unit and integration testing
* temporary-resource isolation
* professional GitHub presentation

---

# Current Status

**Sprint 10 — Testing and Portfolio Polish is in progress.**

Completed sprints:

```text
Sprint 1 — Project Setup and Raw Data Design
Sprint 2 — Extract
Sprint 3 — Transform
Sprint 4 — Validation
Sprint 5 — Load to SQLite
Sprint 6 — SQL Analytics
Sprint 7 — Reports and Exports
Sprint 8 — Charts and Visualization
Sprint 9 — Logging and Error Handling
```

Sprint 10 progress:

```text
Transformation tests completed
→ Validation-rule tests completed
→ Validation coordinator tests completed
→ Database isolation completed
→ Database initialization test completed
→ Database loading test completed
→ Important SQL analytics tests completed
→ CSV export test completed
→ Excel export test completed
→ PNG chart test completed
→ Pipeline failure-path tests completed
→ Pipeline success-path test completed
→ Shared Pytest fixture setup completed
→ Portfolio polish remains
```

The testing phase is now largely complete.

The remaining Sprint 10 work is mainly repository cleanup, documentation, README improvement, and final portfolio presentation.

---

# Current Repository Architecture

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
└── project documentation files
```

The exact repository structure should be reviewed during Portfolio Polish because additional files such as `README.md`, `requirements.txt`, `.gitignore`, and project-tracking Markdown files may also exist.

---

# Main Application Architecture

## `src/main.py`

Responsibilities:

* configures application logging
* coordinates the complete pipeline
* reads the five raw CSV files
* calls the relevant transformation functions
* logs prepared row counts
* runs basic validations
* stops if extraction fails
* stops if validation fails
* initializes and refreshes the SQLite database
* catches SQLite failures
* returns pipeline success as a Boolean
* starts report generation only after successful loading

Main application flow:

```text
main()
↓
run_pipeline()
↓
show_analytics_summary() only when run_pipeline() returns True
```

`main.py` is an orchestration module.

It should coordinate dependencies rather than contain transformation, SQL, export, or chart logic itself.

---

## `src/extract.py`

Responsibilities:

* reads CSV files into Pandas DataFrames
* validates that required source files exist
* logs missing source-file errors
* re-raises `FileNotFoundError` to the pipeline coordinator

Main extraction contract:

```text
valid file path
→ Pandas DataFrame
```

```text
missing file
→ FileNotFoundError
→ run_pipeline() catches it
→ pipeline returns False
```

---

## `src/transform.py`

Responsibilities:

* trims surrounding whitespace
* normalizes relevant text fields
* converts customer emails to lowercase
* converts numeric columns using safe coercion
* converts date columns to Pandas datetime values
* converts invalid date values to `NaT`
* converts invalid numeric values to `NaN`
* calculates:

```text
line_total = quantity × unit_price
```

Transformation functions operate on DataFrames and return transformed DataFrames.

They do not:

```text
read files
write to SQLite
print reports
create charts
```

---

## `src/validate.py`

Responsibilities:

* detects missing values
* detects duplicate IDs
* detects invalid foreign-key references
* returns validation findings as DataFrames
* combines all validation reports into one report

Main validation functions:

```text
check_missing_values()
check_duplicate_ids()
check_invalid_foreign_keys()
run_basic_validations()
```

Current foreign-key relationships checked:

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

Validation occurs before database loading.

The current system relies mainly on Python validation rather than SQLite foreign-key enforcement.

---

## `src/database.py`

Responsibilities:

* creates SQLite connections
* creates the five database tables
* initializes the schema
* clears existing data for full-refresh loading

Current connection target:

```text
data/ecommerce.db
```

Main functions:

```text
create_connection()
create_customers_table()
create_products_table()
create_orders_table()
create_order_items_table()
create_payments_table()
initialize_database()
clear_all_tables()
```

`initialize_database()` creates:

```text
customers
products
orders
order_items
payments
```

`clear_all_tables()` deletes rows in dependency-safe order:

```text
payments
→ order_items
→ orders
→ products
→ customers
```

Current loading strategy:

```text
full refresh
```

Meaning:

```text
initialize tables
→ clear all existing rows
→ load the latest transformed dataset
```

Current limitation:

```text
The entire refresh is not executed as one atomic transaction.
```

If a later table load fails, earlier loads may already have committed.

Atomic pipeline transactions and rollback remain possible future improvements.

---

## `src/load.py`

Responsibilities:

* receives prepared DataFrames
* opens SQLite connections
* appends rows into the matching table
* commits successful inserts
* closes database connections

Main functions:

```text
load_customers()
load_products()
load_orders()
load_order_items()
load_payments()
```

Each function uses:

```python
DataFrame.to_sql(
    if_exists="append",
    index=False,
)
```

Loading functions do not transform or validate the data.

Expected flow:

```text
clean and validated DataFrame
→ loading function
→ SQLite table
```

---

## `src/analytics.py`

Responsibilities:

* executes read-only SQL analytics
* returns results as Pandas DataFrames
* does not print, export, chart, or modify data

Current analytics functions include:

```text
get_orders_by_status_df()
get_total_revenue_df()
get_revenue_by_payment_method_df()
get_average_order_value_df()
get_revenue_by_category_df()
get_best_selling_products_df()
get_customer_order_totals_df()
get_all_customer_spending_df()
get_high_value_customers_df()
get_monthly_revenue_df()
get_orders_with_size_df()
get_order_size_summary_df()
```

Analytics concepts demonstrated:

* `COUNT`
* `SUM`
* `AVG`
* `WHERE`
* `JOIN`
* `LEFT JOIN`
* `GROUP BY`
* `HAVING`
* `ORDER BY`
* `COALESCE`
* parameterized queries
* date grouping using `strftime`
* nested SQL queries
* `CASE` expressions

---

## `src/reports.py`

Responsibilities:

* coordinates report generation
* calls analytics functions
* reuses returned DataFrames
* displays results
* exports selected reports
* sends selected results to chart functions

Expected design:

```text
analytics.py
→ prepares analytical DataFrames

reports.py
→ coordinates presentation and output

display.py
→ prints DataFrames

export.py
→ writes CSV and Excel files

charts.py
→ writes PNG files
```

---

## `src/display.py`

Responsibilities:

* prints DataFrames in a readable terminal format
* keeps terminal presentation separate from analytics and SQL

The current implementation uses formatted DataFrame output through `tabulate`.

---

## `src/export.py`

Responsibilities:

* creates the `reports/` directory
* writes CSV reports
* writes one Excel workbook with multiple worksheets
* logs successful output creation
* logs output failures
* re-raises `OSError` to the reporting boundary

CSV export function:

```text
export_dataframe_to_csv()
```

Excel export function:

```text
export_reports_to_excel()
```

Current Excel workbook:

```text
reports/ecommerce_analytics.xlsx
```

Current worksheets:

```text
Orders by status
Revenue by category
Best selling products
```

The functions use:

```python
index=False
```

to avoid exporting the Pandas index as an additional column.

---

## `src/charts.py`

Responsibilities:

* creates Matplotlib Figures and Axes
* creates charts from prepared analytics DataFrames
* creates the `reports/` directory
* saves charts as PNG files
* logs successful chart creation
* logs and re-raises `OSError`
* closes Figures inside `finally`

Current chart functions:

```text
create_revenue_by_category_chart()
create_best_selling_products_chart()
create_monthly_revenue_chart()
```

Current output files:

```text
reports/revenue_by_category.png
reports/best_selling_products.png
reports/monthly_revenue.png
```

Closing Figures prevents memory leaks and excessive-open-Figure warnings.

---

# Dependency Direction

Current high-level dependency direction:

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

Important architecture rule:

```text
Other modules do not import from main.py.
```

`main.py` is the top-level coordinator.

Lower-level modules should remain reusable and unaware of the application entry point.

---

# Current Pipeline Behavior

`run_pipeline()` currently performs:

1. logs pipeline start
2. reads `customers.csv`
3. transforms customers
4. logs the customer row count
5. reads `products.csv`
6. transforms products
7. logs the product row count
8. reads `orders.csv`
9. transforms orders
10. logs the order row count
11. reads `order_items.csv`
12. transforms order items
13. logs the order-item row count
14. reads `payments.csv`
15. transforms payments
16. logs the payment row count
17. catches `FileNotFoundError`
18. returns `False` if extraction or preparation fails
19. runs `run_basic_validations()`
20. checks whether the validation report is empty
21. prints the validation report when issues exist
22. returns `False` when validation fails
23. initializes the database
24. clears existing rows
25. loads all five transformed DataFrames
26. catches `sqlite3.Error`
27. returns `False` when the database stage fails
28. logs successful completion
29. returns `True`

`main()` performs:

```text
run_pipeline()
→ if False: reporting is skipped
→ if True: show_analytics_summary()
```

Reporting failures are handled separately.

---

# Current Data Flow

```text
raw_data/customers.csv
raw_data/products.csv
raw_data/orders.csv
raw_data/order_items.csv
raw_data/payments.csv
                ↓
             extract.py
                ↓
            transform.py
                ↓
             validate.py
                ↓
      database.py + load.py
                ↓
       data/ecommerce.db
                ↓
            analytics.py
                ↓
             reports.py
       ┌────────┼─────────┐
       ↓        ↓         ↓
 display.py  export.py  charts.py
       ↓        ↓         ↓
 terminal     CSV/Excel   PNG
```

---

# Current Database Schema

## `customers`

```text
customer_id INTEGER PRIMARY KEY
first_name TEXT NOT NULL
last_name TEXT NOT NULL
email TEXT NOT NULL
city TEXT
signup_date TEXT NOT NULL
```

## `products`

```text
product_id INTEGER PRIMARY KEY
product_name TEXT NOT NULL
category TEXT NOT NULL
price REAL NOT NULL
```

## `orders`

```text
order_id INTEGER PRIMARY KEY
customer_id INTEGER NOT NULL
order_date TEXT NOT NULL
order_status TEXT NOT NULL
```

## `order_items`

```text
order_item_id INTEGER PRIMARY KEY
order_id INTEGER NOT NULL
product_id INTEGER NOT NULL
quantity INTEGER NOT NULL
unit_price REAL NOT NULL
line_total REAL NOT NULL
```

## `payments`

```text
payment_id INTEGER PRIMARY KEY
order_id INTEGER NOT NULL
payment_date TEXT NOT NULL
payment_method TEXT NOT NULL
payment_status TEXT NOT NULL
amount REAL NOT NULL
```

Main logical relationships:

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

---

# Current Analytics

## Orders by status

Calculates the number of orders in each status.

```text
GROUP BY order_status
→ COUNT(*)
→ largest group first
```

## Total revenue

Calculates revenue from successful payments only.

```text
WHERE payment_status = 'paid'
→ SUM(amount)
```

## Revenue by payment method

Calculates paid revenue grouped by payment method.

## Average order value

Calculates the average amount among paid payments.

## Revenue by category

Joins:

```text
order_items
→ products
```

Then:

```text
GROUP BY product category
→ SUM(line_total)
```

## Best-selling products

Joins products and order items and calculates total sold quantity.

## Customer spending

Joins:

```text
customers
→ orders
→ payments
```

Then calculates paid spending per customer.

## All-customer spending

Uses `LEFT JOIN` and `COALESCE` so customers without paid orders still appear with:

```text
total_spent = 0
```

## High-value customers

Uses:

```text
WHERE
→ filters individual paid-payment rows

GROUP BY
→ creates one result group per customer

HAVING
→ filters grouped customer totals

?
→ receives the minimum-spending Python parameter
```

## Monthly revenue

Uses:

```sql
strftime('%Y-%m', payment_date)
```

to group paid revenue by month.

## Order-size classification

Uses:

```sql
CASE
```

to classify orders as:

```text
small
medium
large
```

according to total order value.

## Order-size summary

Uses a nested query to count the number of orders in each size category.

---

# Current Generated Outputs

## CSV files

```text
reports/orders_by_status.csv
reports/revenue_by_category.csv
reports/best_selling_products.csv
```

## Excel workbook

```text
reports/ecommerce_analytics.xlsx
```

Worksheets:

```text
Orders by status
Revenue by category
Best selling products
```

## PNG charts

```text
reports/revenue_by_category.png
reports/best_selling_products.png
reports/monthly_revenue.png
```

---

# Logging and Error Handling

Logging is configured once in `main.py`.

Current format includes:

```text
timestamp
log level
module name
message
```

Modules use:

```python
logger = logging.getLogger(__name__)
```

Log levels:

```text
INFO
→ normal progress and successful operations

WARNING
→ validation problems

ERROR
→ failed operations
```

Handled failures:

## Missing source files

```text
FileNotFoundError
→ extraction logs missing path
→ exception is re-raised
→ run_pipeline() catches it
→ pipeline returns False
```

## SQLite failures

```text
sqlite3.Error
→ database initialization, clearing, or loading failed
→ run_pipeline() catches it
→ pipeline returns False
```

## Output failures

```text
OSError
→ CSV, Excel, folder, or chart creation failed
→ module logs output path
→ exception is re-raised
→ reporting boundary catches it
```

## Analytics failures

```text
pd.errors.DatabaseError
→ analytics query failed
→ main reporting boundary logs failure
```

Broad:

```python
except Exception:
```

handling is intentionally avoided.

Exception handling is placed around focused boundaries rather than every individual line.

---

# Current Testing Structure

```text
tests/
├── conftest.py
├── test_transform.py
├── test_validate.py
├── test_database.py
├── test_export.py
├── test_charts.py
└── test_main.py
```

The suite includes both:

```text
unit tests
and
small integration tests
```

---

# Transformation Test Coverage

Current transformation tests protect:

```text
quantity × unit_price
→ correct line_total
```

```text
invalid quantity text
→ NaN
```

```text
surrounding whitespace
→ removed
```

```text
mixed-case email
→ lowercase
```

```text
valid date string
→ pd.Timestamp
```

```text
invalid date string
→ NaT
```

The tests use small in-memory DataFrames and do not read real CSV files.

---

# Validation Test Coverage

## Missing values

Tests verify:

```text
missing values
→ correct column name
→ correct missing count
```

```text
no missing values
→ empty report
```

## Duplicate IDs

Tests verify:

```text
duplicated ID
→ all rows containing that ID are returned
→ issue = duplicate_id
```

## Invalid foreign keys

Tests verify:

```text
foreign key absent from reference table
→ unmatched row returned
→ issue = invalid_foreign_key
```

## Validation coordinator

Tests verify:

```text
five valid relational DataFrames
→ empty combined report
```

```text
order references missing customer
→ invalid_foreign_key issue appears
→ table_name = Orders
→ invalid customer_id is preserved
```

---

# Database Test Isolation

Database tests never use:

```text
data/ecommerce.db
```

They use:

```text
tmp_path
+ monkeypatch
+ temporary SQLite file
```

A temporary connection function is created:

```text
create_temporary_connection()
→ sqlite3.connect(temporary_database_path)
```

The test fixture patches connection references inside:

```text
src.database
src.load
src.analytics
```

This is necessary because each module imported `create_connection` into its own namespace.

Important rule learned:

```text
Patch where the dependency is looked up.
```

Examples:

```text
database.initialize_database()
→ looks up database.create_connection

load.load_customers()
→ looks up load.create_connection

analytics.get_total_revenue_df()
→ looks up analytics.create_connection
```

Each test receives a fresh SQLite database.

Test data does not leak between tests.

---

# Database Test Coverage

## Schema initialization

Tests verify:

```text
initialize_database()
→ creates exactly:
customers
products
orders
order_items
payments
```

The test inspects SQLite metadata through:

```text
sqlite_master
```

## Data loading

Tests verify:

```text
Customers DataFrame
→ load_customers()
→ customer row is stored in SQLite
```

The test reads the stored row back with Pandas.

This verifies the interaction between:

```text
DataFrame columns
SQLite schema
to_sql()
commit behavior
```

---

# SQL Analytics Test Coverage

## Total revenue

Tests verify:

```text
paid 100
failed 900
paid 250
→ total_revenue = 350
```

The failed payment must be excluded.

## Revenue by category

Controlled data contains:

```text
Laptop → Electronics → 1000
Mouse → Electronics → 100
Desk → Furniture → 400
```

Expected result:

```text
Electronics → 1100
Furniture → 400
```

The test protects:

* correct JOIN
* multiple products grouped into one category
* correct SUM
* two category rows
* descending revenue order
* correct output column names

## High-value customers

Controlled data contains:

```text
Maya paid 700
Daniel paid 500
Noa paid 450
Noa failed payment 1000
```

With threshold:

```text
500
```

Expected result:

```text
Maya → 700
Daniel → 500
```

Noa is excluded.

The test protects:

* customers-to-orders JOIN
* orders-to-payments JOIN
* paid-only filtering
* customer grouping
* grouped SUM
* `HAVING`
* safe SQL parameter passing with `?`
* inclusive threshold using `>=`
* descending spending order

---

# Export Test Isolation

Export tests never write to the real:

```text
reports/
```

They use:

```text
isolated_working_directory
```

from:

```text
tests/conftest.py
```

The fixture:

```text
receives tmp_path
→ changes the current working directory
→ causes relative output paths to resolve inside the temporary folder
→ returns the temporary Path
```

Therefore production code such as:

```python
Path("reports")
```

still runs unchanged, but during tests it points to:

```text
temporary_directory/reports
```

---

# CSV Export Test Coverage

Tests verify:

```text
DataFrame
→ export_dataframe_to_csv()
→ reports/<filename>
```

The test confirms:

* the file exists
* the file is a real file
* the CSV is readable
* values match the original DataFrame
* column order is preserved
* the Pandas index is not exported

The test reads the CSV back with:

```python
pd.read_csv()
```

and compares using:

```python
pd.testing.assert_frame_equal()
```

---

# Excel Export Test Coverage

Tests verify:

```text
three DataFrames
→ one Excel workbook
→ three correctly named sheets
```

Expected sheets:

```text
Orders by status
Revenue by category
Best selling products
```

The test confirms:

* workbook file exists
* all expected worksheet names exist
* worksheets are in the intended order
* the correct DataFrame is written to each sheet
* generated workbook can be reopened successfully

Excel may convert equivalent numeric values such as:

```text
5000.0
```

from Pandas `float64` to:

```text
5000
```

as `int64` when read back.

For legitimate Excel round-trip dtype changes, the test uses:

```python
check_dtype=False
```

only where necessary.

The test still checks:

```text
columns
row count
row order
values
worksheet assignment
```

---

# Chart Test Coverage

Chart tests use temporary output directories.

Current chart test verifies:

```text
valid revenue-by-category DataFrame
→ create_revenue_by_category_chart()
→ PNG file is created
```

The test checks:

* expected file exists
* file size is greater than zero
* Matplotlib can read it
* returned image array contains pixel data

The test does not compare exact image pixels.

Exact pixel tests would be fragile because rendering may differ across:

```text
Matplotlib versions
operating systems
fonts
anti-aliasing
layout calculations
```

Testing boundary:

```text
analytics tests
→ verify the numbers

chart tests
→ verify creation of a valid image artifact
```

---

# Pipeline Coordinator Test Coverage

`run_pipeline()` is tested as a coordinator.

The tests replace dependencies with controlled fake functions and verify decisions.

They do not read real CSV files or touch the real database.

## Missing CSV path

Test behavior:

```text
fake csv_to_df raises FileNotFoundError
→ run_pipeline catches it
→ returns False
→ initialize_database is not called
```

## Validation failure path

Test behavior:

```text
fake extraction succeeds
→ fake transformations succeed
→ fake validation returns a non-empty report
→ run_pipeline returns False
→ initialize_database is not called
```

This verifies that the pipeline stops before SQLite when validation fails.

## SQLite failure path

Test behavior:

```text
extraction succeeds
→ transformation succeeds
→ validation returns empty report
→ initialize_database raises sqlite3.Error
→ run_pipeline returns False
→ load_customers is not called
```

This verifies that loading does not continue after a database-stage failure.

## Successful pipeline path

Test behavior:

```text
all controlled dependencies succeed
→ run_pipeline returns True
```

The test records database call order and verifies:

```text
initialize_database
→ clear_all_tables
→ load_customers
→ load_products
→ load_orders
→ load_order_items
→ load_payments
```

This protects both:

```text
which operations ran
and
the sequence in which they ran
```

---

# Shared Test Fixtures

## `initialized_test_database`

Current location:

```text
tests/test_database.py
```

Responsibility:

```text
create temporary SQLite path
→ patch database connection references
→ initialize the real project schema
→ return the temporary database path
```

It remains local because only database-related tests currently need it.

## `isolated_working_directory`

Current location:

```text
tests/conftest.py
```

Responsibility:

```text
create temporary directory
→ temporarily change current working directory
→ return the temporary path
```

It is shared by:

```text
test_export.py
test_charts.py
```

Fixture placement rule:

```text
fixture used only in one test module
→ keep local

fixture shared across test modules
→ place in conftest.py
```

---

# Testing Concepts Learned

* Pytest discovery
* `test_` naming conventions
* Arrange / Act / Assert
* Python `assert`
* focused behavioral tests
* unit tests
* small integration tests
* in-memory DataFrame test data
* `pd.isna()`
* `DataFrame.empty`
* `.at`
* `.iloc`
* filtered-index behavior
* `set()` for order-independent assertions
* exact list comparison for ordered results
* testing observable behavior rather than implementation details
* temporary directories
* temporary SQLite databases
* `tmp_path`
* `monkeypatch`
* `monkeypatch.setattr()`
* `monkeypatch.chdir()`
* patching where dependencies are looked up
* fixture dependency injection
* fixture function scope
* `conftest.py`
* identity fake functions
* no-op fake functions
* fake dependency interfaces
* call counters
* call-order lists
* closures
* function factories
* deliberate exception simulation
* testing that later stages were skipped
* SQL test-data design
* JOIN test design
* aggregation test design
* boundary-value testing
* parameterized SQL
* `WHERE` versus `HAVING`
* CSV round-trip testing
* Excel workbook structure testing
* expected file-format dtype changes
* image artifact validation
* avoiding brittle visual tests

---

# Important Testing Decisions

* Tests must never modify `data/ecommerce.db`.
* Tests must never overwrite real output files.
* Tests create their own minimal controlled data.
* Transformation tests do not read CSV files.
* Database tests use real SQLite behavior.
* Analytics tests use real SQL against temporary databases.
* Coordinator tests fake dependencies and verify decisions.
* Test data should be designed so incorrect implementations fail.
* Tests should not depend on execution order.
* Every temporary database test receives a clean database.
* Every temporary output test receives a clean working directory.
* Tests do not assert row order unless the function promises an order.
* Exact chart pixels are not tested.
* Fixtures should prepare infrastructure, not hide business behavior.
* Production code should not be changed only to make tests easier.
* Testing every analytics function is unnecessary when it would duplicate already-covered SQL patterns.
* Important contracts receive tests; trivial implementation details do not.

---

# Current Test Suite Scope

Current meaningful coverage includes:

```text
Transform behavior
Validation behavior
Validation coordination
Database schema creation
DataFrame-to-SQLite loading
Paid-revenue analytics
JOIN and category aggregation
Parameterized high-value-customer analytics
CSV export
Excel workbook export
PNG creation
Missing-source failure
Validation-stop behavior
SQLite failure handling
Successful pipeline orchestration
Database-operation order
```

The suite is intended to provide confidence in the project’s most important behavior, not maximize the number of test functions.

---

# Current Learning Direction

The project-learning workflow remains:

1. explain the new concept
2. explain why it matters
3. teach exact syntax
4. explain execution flow
5. show an unrelated example
6. explain common mistakes
7. assign one focused project task
8. user implements the task
9. review only important issues
10. continue efficiently

The project goal is both:

```text
finish a professional portfolio project
and
develop transferable Data Engineering and Python skills
```

---

# Remaining Sprint 10 Work

The major testing work is complete.

Remaining tasks:

## Full test verification

Run:

```bash
python -m pytest -v
```

Confirm:

```text
all tests pass
no test touches real data or reports
no order-dependent failures exist
```

## Repository structure review

Review:

```text
folder names
file placement
project entry point
test organization
generated files
documentation files
```

## README improvement

The README should clearly explain:

* project purpose
* project architecture
* ETL flow
* database schema
* major technologies
* project features
* analytics included
* testing strategy
* generated outputs
* setup instructions
* environment creation
* dependency installation
* how to run the pipeline
* how to run tests
* example output
* project limitations
* future improvements

## Architecture documentation

Document:

```text
module responsibilities
dependency direction
data flow
database schema
full-refresh strategy
error boundaries
testing strategy
```

## `requirements.txt` review

Confirm that required packages are included and unnecessary environment-specific dependencies are excluded.

Likely project dependencies include packages such as:

```text
pandas
matplotlib
tabulate
openpyxl
pytest
```

The final list must reflect the actual imports and execution requirements.

## `.gitignore` review

Review whether to ignore:

```text
.venv/
__pycache__/
.pytest_cache/
.DS_Store
editor-specific files
temporary test artifacts
```

Decide intentionally whether these should be committed:

```text
data/ecommerce.db
reports/*.csv
reports/*.xlsx
reports/*.png
```

For a portfolio project, selected sample outputs may be useful to keep in GitHub, but generated noise should be avoided.

## Code cleanup

Review:

```text
unused imports
formatting
line spacing
function naming
type hints
long lines
duplicate setup
unnecessary variables
comment quality
```

Do not perform cosmetic refactoring that makes the code harder to understand.

## Generated-output review

Run the complete application:

```bash
python -m src.main
```

Verify:

```text
database is created successfully
all reports are generated
Excel workbook opens
CSV files contain expected data
PNG files open correctly
terminal output is readable
logs are useful
```

## Final GitHub review

Review the repository as if evaluating a junior Data Engineering candidate.

Questions to answer:

```text
Can a new reader understand the project quickly?
Can they install and run it?
Can they understand the architecture?
Can they see meaningful SQL and ETL work?
Can they see testing and error handling?
Are outputs easy to inspect?
Are there unnecessary files?
Does the README communicate the project professionally?
```

---

# Next Session

Continue Sprint 10 with the final Portfolio Polish stage.

Recommended order:

```text
1. Run and inspect the complete test suite
2. Inspect the repository tree
3. Review the current README
4. Learn the structure of a professional portfolio README
5. Rewrite and improve README.md
6. Document architecture and design decisions
7. Review requirements.txt
8. Review .gitignore
9. Clean unused imports and formatting
10. Run the full pipeline
11. Inspect all generated outputs
12. Perform final GitHub review
13. Complete Sprint 10
14. Decide whether the project is finished or needs one final small improvement
```

The next session should not return to writing many additional tests unless a meaningful untested risk is discovered during final review.

The main focus is now:

```text
clarity
reproducibility
professional presentation
portfolio quality
```
