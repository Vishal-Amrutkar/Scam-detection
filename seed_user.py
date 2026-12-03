#!/usr/bin/env python3
"""Seed database with admin user."""
import sys
import os
import bcrypt

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv
load_dotenv()

import mysql.connector


def seed_database():
    """Seed the database with initial data."""
    conn = mysql.connector.connect(
        host='localhost',
        port=3306,
        database='scam_detection',
        user='root',
        password='root'
    )
    cursor = conn.cursor()

    # Check if admin user already exists
    cursor.execute("SELECT id FROM users WHERE username = %s", ('admin',))
    if cursor.fetchone() is None:
        # Create admin user
        password_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        cursor.execute(
            """
            INSERT INTO users (username, email, password_hash, role, is_active)
            VALUES (%s, %s, %s, %s, %s)
            """,
            ('admin', 'admin@scamdetect.local', password_hash, 'admin', True)
        )
        print("✓ Admin user created successfully.")
    else:
        print("✓ Admin user already exists.")

    conn.commit()

    # Verify
    cursor.execute("SELECT id, username, role, is_active FROM users")
    print("\nUsers in database:")
    for row in cursor.fetchall():
        print(f"  - {row[1]} ({row[2]}) - active: {row[3]}")

    print("\nDefault admin credentials:")
    print("  Username: admin")
    print("  Password: admin123")

    conn.close()


if __name__ == '__main__':
    seed_database()
