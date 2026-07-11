import sqlite3
import pandas as pd
from src.database import(
    create_connection,
)



def get_orders_by_status_df() -> pd.DataFrame:

    with create_connection() as connection:    
        query = """
        SELECT 
            order_status,
            COUNT(*) AS number_of_orders
        FROM orders
        GROUP BY order_status
        ORDER BY number_of_orders DESC;
        """
        df = pd.read_sql_query(query, connection)

    return df

def get_total_revenue_df() -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT SUM(amount) AS total_revenue
        FROM payments
        WHERE payment_status = 'paid';
        """
        df = pd.read_sql_query(query, connection)

    return df

def get_revenue_by_payment_method_df() -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT 
            payment_method,
            SUM(amount) AS total_revenue
        FROM payments
        WHERE payment_status = 'paid'
        GROUP BY payment_method
        ORDER BY total_revenue DESC;
        """
        df = pd.read_sql_query(query, connection)

    return df


def get_average_order_value_df() -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT 
            AVG(amount) AS average_order_value
        FROM payments
        WHERE payment_status = 'paid'
        """
        df = pd.read_sql_query(query, connection)

    return df

def get_revenue_by_category_df() -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT 
            products.category,
            SUM(order_items.line_total) AS total_revenue
        FROM order_items
        JOIN products
            ON order_items.product_id = products.product_id
        GROUP BY products.category
        ORDER BY total_revenue DESC;
        """
        df = pd.read_sql_query(query, connection)

    return df

def get_best_selling_products_df() -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT 
            products.product_id,
            products.product_name,
            SUM(order_items.quantity) AS units_sold
        FROM order_items
        JOIN products
            ON order_items.product_id = products.product_id
        GROUP BY products.product_id , products.product_name
        ORDER BY units_sold DESC
        """
        df = pd.read_sql_query(query, connection)

    return df


def get_customer_order_totals_df() -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT 
            customers.customer_id,
            customers.first_name,
            customers.last_name,
            SUM(payments.amount) AS total_spent
        FROM customers
        JOIN orders
            ON customers.customer_id = orders.customer_id
        JOIN payments
            ON orders.order_id = payments.order_id
        WHERE payment_status = 'paid'
        GROUP BY
            customers.customer_id,
            customers.first_name,
            customers.last_name
        ORDER BY total_spent DESC    
        """
        df = pd.read_sql_query(query, connection)

    return df

def get_all_customer_spending_df() -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT 
            customers.customer_id,
            customers.first_name,
            customers.last_name,
            COALESCE(SUM(payments.amount), 0) AS total_spent
        FROM customers
        LEFT JOIN orders
            ON customers.customer_id = orders.customer_id
        LEFT JOIN payments
            ON orders.order_id = payments.order_id
            AND payment_status = 'paid'
        GROUP BY
            customers.customer_id,
            customers.first_name,
            customers.last_name
        ORDER BY total_spent DESC    
        """
        df = pd.read_sql_query(query, connection)

    return df


def get_high_value_customers_df(minimum_spending: float) -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT 
            customers.customer_id,
            customers.first_name,
            customers.last_name,
            SUM(payments.amount) AS total_spent
        FROM customers
        JOIN orders
            ON customers.customer_id = orders.customer_id
        JOIN payments
            ON orders.order_id = payments.order_id
        WHERE payment_status = 'paid'
        GROUP BY
            customers.customer_id,
            customers.first_name,
            customers.last_name
        HAVING SUM(payments.amount) >= ?
        ORDER BY total_spent DESC    
        """
    
        df = pd.read_sql_query(query, connection, params=(minimum_spending,))

    return df


def get_monthly_revenue_df() -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT 
            strftime('%Y-%m', payment_date) AS payment_month,
            SUM(amount) AS month_payment
        FROM payments
        WHERE payment_status = 'paid'
        GROUP BY strftime('%Y-%m', payment_date)
        ORDER BY payment_month ASC
        """
        df = pd.read_sql_query(query, connection)

    return df

def get_orders_with_size_df() -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT 
            order_id,
            SUM(line_total) AS order_total,
            CASE 
                WHEN SUM(line_total) >= 1000 THEN 'large'
                WHEN SUM(line_total) >= 300 THEN 'medium'
                ELSE 'small'
            END AS order_size
        FROM order_items
        GROUP BY order_id
        ORDER BY order_total DESC
        """
        df = pd.read_sql_query(query, connection)

    return df

def get_order_size_summary_df() -> pd.DataFrame:
    
    with create_connection() as connection:    
        query = """
        SELECT 
            order_size,
            COUNT(*) AS number_of_orders

        FROM (
            SELECT 
                order_id,
                SUM(line_total) AS order_total,
                CASE 
                    WHEN SUM(line_total) >= 1000 THEN 'large'
                    WHEN SUM(line_total) >= 300 THEN 'medium'
                    ELSE 'small'
                END AS order_size
            FROM order_items
            GROUP BY order_id
        ) AS classified_orders
        GROUP BY order_size
        ORDER BY number_of_orders DESC
        """
        df = pd.read_sql_query(query, connection)
        
    return df




















