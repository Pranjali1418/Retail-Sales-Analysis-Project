
import mysql.connector

from config import get_database_config


def connect():
    """Open and return a connection to the configured MySQL database."""
    return mysql.connector.connect(**get_database_config())


def fetch_all(sql, params=None):
    """Run a read query safely and return all rows as dictionaries."""
    connection = connect()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(sql, params or ())
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()


def add_sale(customer_id, product_id, quantity, sale_date):
    """Insert a sale using a parameterized query and commit the transaction."""
    connection = connect()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO sales (customer_id, product_id, quantity, sale_date) "
            "VALUES (%s, %s, %s, %s)",
            (customer_id, product_id, quantity, sale_date),
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()
