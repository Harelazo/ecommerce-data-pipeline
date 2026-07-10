# 🚀 PROJECT_2_START.md

# Project 2

**Name:** E-commerce Orders Data Pipeline / Mini Data Warehouse

---

# Project Goal

Build a practical Data Engineering project that processes raw e-commerce order data into clean, structured, analytical data.

The project should demonstrate an end-to-end data pipeline:

```text
Raw CSV files
↓
Extract
↓
Clean / Validate
↓
Load into SQLite
↓
Build analytics tables
↓
Create reports / charts / exports

The goal is to move beyond a simple CLI app and start thinking like a Data Engineer.

Why This Project

Project 1, Expense Analytics, taught:

Python
SQLite
Pandas
Matplotlib
CSV / Excel export
CLI structure
Refactoring
GitHub workflow

Project 2 should build on that and add real Data Engineering concepts:

ETL
Raw data ingestion
Data cleaning
Data validation
Staging tables
Fact and dimension tables
Warehouse-style modeling
Multi-table relationships
Analytics layer
Business reports
Project Concept

We will simulate an e-commerce business.

The project will use raw CSV files such as:

raw_data/customers.csv
raw_data/products.csv
raw_data/orders.csv
raw_data/order_items.csv
raw_data/payments.csv

The pipeline will read those files, clean and validate them, load them into a SQLite database, and create analytics outputs.

Example Business Questions

The final project should answer questions like:

How much revenue did the store make by month?
What are the top selling products?
Which product categories generate the most revenue?
What is the average order value?
How many orders were paid successfully vs failed?
Which customers placed the most orders?
How many new vs returning customers exist?
Which orders have data quality issues?
Expected Outputs

The project should create visible outputs, because visual progress helps me stay motivated.

Possible outputs:

reports/revenue_by_month.png
reports/top_products.png
reports/orders_by_status.png
reports/category_revenue.png
export_reports/monthly_revenue.csv
export_reports/top_products.xlsx
export_reports/data_quality_report.csv

The app should also print useful tables in the terminal.

Initial Architecture Idea
ecommerce_data_pipeline/

README.md
requirements.txt
.gitignore

raw_data/
├── customers.csv
├── products.csv
├── orders.csv
├── order_items.csv
└── payments.csv

data/
└── ecommerce.db

reports/
└── generated charts

export_reports/
└── generated CSV / Excel reports

src/
├── __init__.py
├── main.py
├── extract.py
├── transform.py
├── validate.py
├── load.py
├── database.py
├── analytics.py
├── charts.py
└── export.py

tests/
└── test_*.py

This structure is only a starting point. It can be adjusted during the project.

File Responsibility Ideas
main.py

Responsible for running the pipeline or showing a simple CLI.

Possible commands:

Run full pipeline
Load raw data
Validate data
Build analytics tables
Generate reports
Exit
extract.py

Responsible for reading raw CSV files.

Input:

raw_data/*.csv

Output:

Pandas DataFrames
transform.py

Responsible for cleaning and transforming data.

Examples:

Clean column names
Convert dates
Convert amounts to numeric values
Standardize text values
Remove or flag invalid rows
validate.py

Responsible for data quality checks.

Examples:

Missing customer IDs
Invalid product IDs
Negative prices
Invalid order dates
Payments without matching orders
Duplicate IDs
load.py

Responsible for loading clean data into SQLite.

database.py

Responsible for database connection, table creation, and SQL helpers.

analytics.py

Responsible for analytical queries and DataFrame reports.

charts.py

Responsible for creating chart files.

export.py

Responsible for exporting reports to CSV / Excel.

Important Rules

Do not start with advanced tools.

Do not use Airflow, Docker, Spark, or cloud tools at the beginning.

Start simple:

Python
Pandas
SQLite
Matplotlib
CSV
Pytest

Only after the basic pipeline works, consider upgrades.

Suggested Sprint Plan
Sprint 1 — Project Setup + Raw Data Design

Goal:

Create the project structure and design the raw CSV files.

Tasks:

Create folders
Create initial files
Define raw CSV columns
Create small sample data
Decide what each file represents

No heavy ETL yet.

Sprint 2 — Extract Raw CSV Files

Goal:

Read raw CSV files into Pandas DataFrames.

Concepts:

pd.read_csv
file paths
folder structure
basic previewing
checking row counts
Sprint 3 — Clean + Transform Data

Goal:

Convert raw messy data into clean DataFrames.

Concepts:

clean column names
date conversion
numeric conversion
text cleanup
handling missing values
standardizing categories/statuses
Sprint 4 — Data Validation

Goal:

Detect bad or suspicious data before loading.

Concepts:

missing values
duplicate IDs
invalid foreign keys
negative amounts
invalid dates
validation reports
Sprint 5 — Load to SQLite

Goal:

Create database tables and load cleaned data.

Concepts:

SQLite schema
table creation
insert/load data
staging layer
database as processed storage
Sprint 6 — Warehouse Tables

Goal:

Create analytics-friendly tables.

Concepts:

fact tables
dimension tables
joins
star schema basics
business metrics

Possible tables:

dim_customers
dim_products
dim_dates
fact_orders
fact_order_items
Sprint 7 — Analytics Reports

Goal:

Create business reports.

Possible reports:

Monthly revenue
Top products
Revenue by category
Orders by status
Average order value
Payment success rate
Sprint 8 — Charts + Exports

Goal:

Create visual and file outputs.

Outputs:

PNG charts
CSV exports
Excel exports
Sprint 9 — README + Portfolio Polish

Goal:

Prepare the project for GitHub.

Tasks:

Professional README
Architecture explanation
How to run
Features
Example outputs
What was learned
Final cleanup
Learning Workflow for This Project

The assistant should not write the full code upfront.

Workflow:

Explain the concept.
Show simple examples if needed.
Give a small task.
I write the code.
I paste the code.
The assistant reviews important issues only.
Continue to the next step.

---

# End-of-Session Workflow

At the end of each learning session, the assistant should help me close the session properly.

Before ending, do the following:

1. Summarize what we completed today.
2. Summarize what changed in the project.
3. List the current architecture / files we touched.
4. Explain what the next step is.
5. Help me update the session documentation if needed.
6. Help me commit and push to GitHub if I ask.
7. Give me a short message I can paste into the next ChatGPT session.

The assistant should not make the daily/project summaries too long.

The summaries are mainly for continuity between ChatGPT sessions, not for public portfolio documentation.

Important files for session continuity:

```text
LEARNING_PROFILE.md
PROJECT_2_START.md
DAILY_REPORT.md
PROJECT_STATE.md
If DAILY_REPORT.md and PROJECT_STATE.md do not exist yet, create them during the first or second session.

Recommended session ending structure:

1. What we completed
2. Current project state
3. Important decisions
4. Bugs/issues solved
5. What to do next session
6. Git status / commit suggestion

When I say something like:

בוא נסגור סשן
תעדכן daily
תעדכן project state
איך לפתוח שיחה חדשה

the assistant should understand that I want to prepare continuity files and a next-chat prompt.

