import sqlite3

def create_connection(file_path: str):
    connection = sqlite3.connect(file_path)
    return connection


def create_customers_table() -> None:
    connection = create_connection("data/ecommerce.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY ,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL,
            city TEXT,
            signup_date TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def create_products_table() -> None:
    connection = create_connection("data/ecommerce.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def create_orders_table() -> None:
    connection = create_connection("data/ecommerce.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            order_status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def create_order_items_table() -> None:
    connection = create_connection("data/ecommerce.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            line_total REAL NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def create_payments_table() -> None:
    connection = create_connection("data/ecommerce.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            payment_date TEXT NOT NULL,
            payment_method TEXT NOT NULL,
            payment_status TEXT NOT NULL,
            amount REAL NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def initialize_database() -> None:
    create_customers_table()
    create_products_table()
    create_orders_table()
    create_order_items_table()
    create_payments_table()


def clear_all_tables() -> None:
    connection = create_connection("data/ecommerce.db")
    cursor = connection.cursor()

    cursor.executescript("""
        DELETE FROM payments;
        DELETE FROM order_items;
        DELETE FROM orders;
        DELETE FROM products;
        DELETE FROM customers;           
    """)

    connection.commit()
    connection.close()

