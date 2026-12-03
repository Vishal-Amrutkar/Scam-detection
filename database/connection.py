"""
Database connection module.
Handles MySQL database connections using mysql-connector-python.
"""

import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    """
    Create and return a database connection.

    Returns:
        mysql.connector.connection: Database connection object

    Raises:
        Error: If connection fails
    """
    try:
        connection = mysql.connector.connect(
            host=os.getenv('DATABASE_HOST', 'localhost'),
            port=int(os.getenv('DATABASE_PORT', 3306)),
            database=os.getenv('DATABASE_NAME', 'scam_detection'),
            user=os.getenv('DATABASE_USER', 'root'),
            password=os.getenv('DATABASE_PASSWORD', 'root')
        )
        return connection
    except Error as e:
        raise Exception(f"Database connection failed: {str(e)}")


def close_connection(connection):
    """
    Close the database connection.

    Args:
        connection: Database connection object to close
    """
    if connection and connection.is_connected():
        connection.close()


def execute_query(query, params=None, fetch=False):
    """
    Execute a database query.

    Args:
        query: SQL query string with placeholders
        params: Tuple of parameters for the query
        fetch: If True, fetch and return results

    Returns:
        Results if fetch=True, otherwise affected row count
    """
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)

        if fetch:
            result = cursor.fetchall()
            return result

        connection.commit()
        return cursor.rowcount

    except Error as e:
        raise Exception(f"Query execution failed: {str(e)}")
    finally:
        if connection:
            close_connection(connection)
