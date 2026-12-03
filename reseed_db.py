"""
Seed database with initial data after recreation.
"""

import bcrypt
import mysql.connector
from dotenv import load_dotenv
load_dotenv()

conn = mysql.connector.connect(
    host='localhost',
    port=3306,
    database='scam_detection',
    user='root',
    password='root'
)
cursor = conn.cursor()

print("Seeding database with initial data...")

# 1. Create admin user
password_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
cursor.execute("""
    INSERT INTO users (name, email, password_hash, role)
    VALUES (%s, %s, %s, %s)
""", ('Admin User', 'admin@scamdetect.local', password_hash, 'admin'))
admin_id = cursor.lastrowid
print(f"✓ Created admin user (ID: {admin_id})")

# 2. Create test user
password_hash = bcrypt.hashpw('test123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
cursor.execute("""
    INSERT INTO users (name, email, password_hash, role)
    VALUES (%s, %s, %s, %s)
""", ('Test User', 'test@example.com', password_hash, 'user'))
test_user_id = cursor.lastrowid
print(f"✓ Created test user (ID: {test_user_id})")

# 3. Create default detection service
cursor.execute("""
    INSERT INTO detection_services (model_name, version)
    VALUES (%s, %s)
""", ('Text Spam Detector', 'v1.0'))
service_id = cursor.lastrowid
print(f"✓ Created detection service (ID: {service_id})")

# 4. Create default dataset
cursor.execute("""
    INSERT INTO datasets (name, source, approved, is_active)
    VALUES (%s, %s, %s, %s)
""", ('SMS Spam Collection', 'https://archive.ics.uci.edu/dataset/228/sms+spam+collection', True, True))
dataset_id = cursor.lastrowid
print(f"✓ Created dataset (ID: {dataset_id})")

conn.commit()

# Verify
cursor.execute("SELECT user_id, name, email, role FROM users")
users = cursor.fetchall()
print(f"\n✓ Users in database:")
for user in users:
    print(f"  - ID: {user[0]}, Name: {user[1]}, Email: {user[2]}, Role: {user[3]}")

print("\n✓ Default credentials:")
print("  Admin - Email: admin@scamdetect.local, Password: admin123")
print("  User  - Email: test@example.com, Password: test123")

conn.close()
print("\n✓ Database seeding completed!")
