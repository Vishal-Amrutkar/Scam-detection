"""
Database initialization script.
Creates the database schema and seeds initial data.
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.connection import get_connection, close_connection


def init_database():
    """Initialize the database with schema."""
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

        # Read and execute schema
        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        with open(schema_path, 'r') as f:
            schema_sql = f.read()

        # Execute schema in batches - filter out comment lines and empty statements
        for statement in schema_sql.split(';'):
            # Remove full-line comments before checking/executing
            lines = [line for line in statement.splitlines() if not line.strip().startswith('--')]
            statement = '\n'.join(lines).strip()
            if statement:
                cursor.execute(statement)

        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

        connection.commit()
        print("Database schema created successfully.")

        # Verify tables were created
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print(f"Created tables: {[t[0] for t in tables]}")

    except Exception as e:
        print(f"Error initializing database: {str(e)}")
        raise
    finally:
        if connection and connection.is_connected():
            close_connection(connection)


if __name__ == '__main__':
    init_database()
