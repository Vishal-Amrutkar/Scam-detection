"""
Recreate database tables according to PDF specifications.
"""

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

# Drop existing tables
print("Dropping existing tables...")
cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
cursor.execute("DROP TABLE IF EXISTS model_evaluations")
cursor.execute("DROP TABLE IF EXISTS indicators")
cursor.execute("DROP TABLE IF EXISTS reports")
cursor.execute("DROP TABLE IF EXISTS risk_assessments")
cursor.execute("DROP TABLE IF EXISTS scans")
cursor.execute("DROP TABLE IF EXISTS datasets")
cursor.execute("DROP TABLE IF EXISTS detection_services")
cursor.execute("DROP TABLE IF EXISTS users")
cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
print("✓ Old tables dropped")

# 1. Users Table
cursor.execute("""
    CREATE TABLE users (
        user_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        email VARCHAR(100) NOT NULL UNIQUE,
        password_hash VARCHAR(255) NOT NULL,
        role ENUM('user', 'admin') DEFAULT 'user',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        INDEX idx_email (email),
        INDEX idx_role (role)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
""")
print("✓ Created users table")

# 2. Detection Service Table
cursor.execute("""
    CREATE TABLE detection_services (
        service_id INT AUTO_INCREMENT PRIMARY KEY,
        model_name VARCHAR(100) NOT NULL,
        version VARCHAR(50) NOT NULL,
        last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        INDEX idx_model_name (model_name)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
""")
print("✓ Created detection_services table")

# 3. Dataset Table
cursor.execute("""
    CREATE TABLE datasets (
        dataset_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL UNIQUE,
        source VARCHAR(255),
        approved BOOLEAN DEFAULT FALSE,
        is_active BOOLEAN DEFAULT FALSE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        INDEX idx_is_active (is_active)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
""")
print("✓ Created datasets table")

# 4. Scan Record Table
cursor.execute("""
    CREATE TABLE scan_records (
        record_id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        service_id INT NOT NULL,
        channel VARCHAR(50),
        sender VARCHAR(100),
        input_type ENUM('text', 'url') NOT NULL,
        content TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
        FOREIGN KEY (service_id) REFERENCES detection_services(service_id) ON DELETE CASCADE,
        INDEX idx_user_id (user_id),
        INDEX idx_service_id (service_id),
        INDEX idx_input_type (input_type),
        INDEX idx_created_at (created_at)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
""")
print("✓ Created scan_records table")

# 5. Risk Assessment Table
cursor.execute("""
    CREATE TABLE risk_assessments (
        assessment_id INT AUTO_INCREMENT PRIMARY KEY,
        record_id INT NOT NULL,
        result ENUM('legitimate', 'suspicious') NOT NULL,
        risk_score DECIMAL(5, 2) NOT NULL,
        risk_level ENUM('low', 'medium', 'high') NOT NULL,
        explanation TEXT,
        assessed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (record_id) REFERENCES scan_records(record_id) ON DELETE CASCADE,
        INDEX idx_record_id (record_id),
        INDEX idx_risk_level (risk_level),
        INDEX idx_result (result)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
""")
print("✓ Created risk_assessments table")

# 6. Indicator Table
cursor.execute("""
    CREATE TABLE indicators (
        indicator_id INT AUTO_INCREMENT PRIMARY KEY,
        record_id INT NOT NULL,
        indicator_type VARCHAR(100) NOT NULL,
        indicator_value TEXT NOT NULL,
        detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (record_id) REFERENCES scan_records(record_id) ON DELETE CASCADE,
        INDEX idx_record_id (record_id),
        INDEX idx_indicator_type (indicator_type)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
""")
print("✓ Created indicators table")

# 7. Report Table
cursor.execute("""
    CREATE TABLE reports (
        report_id INT AUTO_INCREMENT PRIMARY KEY,
        record_id INT NOT NULL,
        user_id INT NOT NULL,
        description TEXT NOT NULL,
        status ENUM('pending', 'reviewed', 'actioned') DEFAULT 'pending',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        reviewed_at TIMESTAMP NULL,
        FOREIGN KEY (record_id) REFERENCES scan_records(record_id) ON DELETE CASCADE,
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
        INDEX idx_record_id (record_id),
        INDEX idx_user_id (user_id),
        INDEX idx_status (status)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
""")
print("✓ Created reports table")

# 8. Model Evaluation Table
cursor.execute("""
    CREATE TABLE model_evaluations (
        evaluation_id INT AUTO_INCREMENT PRIMARY KEY,
        dataset_id INT NOT NULL,
        service_id INT NOT NULL,
        accuracy DECIMAL(6, 4) NOT NULL,
        precision_score DECIMAL(6, 4) NOT NULL,
        recall_score DECIMAL(6, 4) NOT NULL,
        f1_score DECIMAL(6, 4) NOT NULL,
        tp INT NOT NULL,
        fp INT NOT NULL,
        tn INT NOT NULL,
        fn INT NOT NULL,
        evaluated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (dataset_id) REFERENCES datasets(dataset_id) ON DELETE CASCADE,
        FOREIGN KEY (service_id) REFERENCES detection_services(service_id) ON DELETE CASCADE,
        INDEX idx_dataset_id (dataset_id),
        INDEX idx_service_id (service_id)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
""")
print("✓ Created model_evaluations table")

conn.commit()

# Verify tables
cursor.execute("SHOW TABLES")
tables = [t[0] for t in cursor.fetchall()]
print(f"\n✓ All tables created successfully!")
print(f"Total tables: {len(tables)}")
print(f"Tables: {', '.join(tables)}")

conn.close()
