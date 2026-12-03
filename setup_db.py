#!/usr/bin/env python3
"""Setup database tables."""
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

# Create tables directly
tables = {
    'users': """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) NOT NULL UNIQUE,
            email VARCHAR(100) NOT NULL UNIQUE,
            password_hash VARCHAR(255) NOT NULL,
            role ENUM('user', 'admin') DEFAULT 'user',
            is_active BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            INDEX idx_username (username),
            INDEX idx_email (email),
            INDEX idx_role (role),
            INDEX idx_is_active (is_active)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    'scans': """
        CREATE TABLE IF NOT EXISTS scans (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL,
            scan_type ENUM('text', 'url') NOT NULL,
            content TEXT NOT NULL,
            scan_result ENUM('legitimate', 'suspicious') NOT NULL,
            risk_level ENUM('low', 'medium', 'high') NOT NULL,
            confidence_score DECIMAL(5, 2) NOT NULL,
            detected_indicators JSON,
            scan_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            INDEX idx_user_id (user_id),
            INDEX idx_scan_type (scan_type),
            INDEX idx_scan_result (scan_result),
            INDEX idx_risk_level (risk_level),
            INDEX idx_scan_timestamp (scan_timestamp)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    'risk_assessments': """
        CREATE TABLE IF NOT EXISTS risk_assessments (
            id INT AUTO_INCREMENT PRIMARY KEY,
            scan_id INT NOT NULL,
            text_indicators JSON,
            url_features JSON,
            ml_confidence DECIMAL(5, 2) NOT NULL,
            rule_based_score DECIMAL(5, 2) NOT NULL,
            overall_risk_level ENUM('low', 'medium', 'high') NOT NULL,
            reasons TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (scan_id) REFERENCES scans(id) ON DELETE CASCADE,
            INDEX idx_scan_id (scan_id),
            INDEX idx_overall_risk_level (overall_risk_level)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    'reports': """
        CREATE TABLE IF NOT EXISTS reports (
            id INT AUTO_INCREMENT PRIMARY KEY,
            scan_id INT NOT NULL,
            user_id INT NOT NULL,
            reason TEXT NOT NULL,
            status ENUM('pending', 'reviewed', 'actioned') DEFAULT 'pending',
            admin_response TEXT,
            reviewed_at TIMESTAMP NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (scan_id) REFERENCES scans(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            INDEX idx_scan_id (scan_id),
            INDEX idx_user_id (user_id),
            INDEX idx_status (status),
            INDEX idx_created_at (created_at)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    'datasets': """
        CREATE TABLE IF NOT EXISTS datasets (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL UNIQUE,
            description TEXT,
            source_url VARCHAR(255),
            file_path VARCHAR(255) NOT NULL,
            total_records INT DEFAULT 0,
            spam_count INT DEFAULT 0,
            ham_count INT DEFAULT 0,
            is_active BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            INDEX idx_is_active (is_active),
            INDEX idx_name (name)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    'indicators': """
        CREATE TABLE IF NOT EXISTS indicators (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL UNIQUE,
            description TEXT,
            category ENUM('text', 'url', 'behavioral') NOT NULL,
            weight DECIMAL(5, 2) DEFAULT 1.0,
            is_active BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            INDEX idx_category (category),
            INDEX idx_is_active (is_active)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    'model_evaluations': """
        CREATE TABLE IF NOT EXISTS model_evaluations (
            id INT AUTO_INCREMENT PRIMARY KEY,
            model_version VARCHAR(50) NOT NULL,
            accuracy DECIMAL(6, 4) NOT NULL,
            precision_score DECIMAL(6, 4) NOT NULL,
            recall_score DECIMAL(6, 4) NOT NULL,
            f1_score DECIMAL(6, 4) NOT NULL,
            confusion_matrix JSON,
            evaluation_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            notes TEXT,
            INDEX idx_model_version (model_version),
            INDEX idx_evaluation_timestamp (evaluation_timestamp)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """
}

for name, query in tables.items():
    try:
        cursor.execute(query)
        print(f"✓ Created table: {name}")
    except Exception as e:
        print(f"✗ Error creating {name}: {e}")

conn.commit()

# Check tables
cursor.execute("SHOW TABLES")
tables = cursor.fetchall()
print(f"\nTables in database: {[t[0] for t in tables]}")

conn.close()
