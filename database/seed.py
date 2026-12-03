"""
Database seeding script.
Creates initial admin user and loads the SMS spam dataset.
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import bcrypt
from database.connection import get_connection, close_connection


def hash_password(password):
    """Hash a password using bcrypt."""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')


def seed_database():
    """Seed the database with initial data."""
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        # Check if admin user already exists
        cursor.execute("SELECT user_id FROM users WHERE email = %s", ('admin@scamdetect.local',))
        if cursor.fetchone() is None:
            # Create admin user
            password_hash = hash_password('admin123')
            cursor.execute(
                """
                INSERT INTO users (name, email, password_hash, role)
                VALUES (%s, %s, %s, %s)
                """,
                ('Admin User', 'admin@scamdetect.local', password_hash, 'admin')
            )
            print("Admin user created successfully.")

        # Check if normal user already exists
        cursor.execute("SELECT user_id FROM users WHERE email = %s", ('user@scamdetect.local',))
        if cursor.fetchone() is None:
            # Create normal user
            password_hash = hash_password('user123')
            cursor.execute(
                """
                INSERT INTO users (name, email, password_hash, role)
                VALUES (%s, %s, %s, %s)
                """,
                ('Test User', 'user@scamdetect.local', password_hash, 'user')
            )
            print("Normal user created successfully.")

        # Check if dataset is already loaded
        cursor.execute("SELECT dataset_id FROM datasets WHERE name = %s", ('SMS Spam Collection',))
        if cursor.fetchone() is None:
            # Insert dataset record
            cursor.execute(
                """
                INSERT INTO datasets (name, source, approved, is_active)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    'SMS Spam Collection',
                    'https://archive.ics.uci.edu/dataset/228/sms+spam+collection',
                    True,
                    True
                )
            )
            print("Dataset record created successfully.")

        connection.commit()
        print("\nDatabase seeding completed.")
        print("Default admin credentials:")
        print("  Email: admin@scamdetect.local")
        print("  Password: admin123")

    except Exception as e:
        print(f"Error seeding database: {str(e)}")
        raise
    finally:
        if connection and connection.is_connected():
            close_connection(connection)


if __name__ == '__main__':
    seed_database()
