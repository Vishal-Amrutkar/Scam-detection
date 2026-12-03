-- Scam Detection System Database Schema
-- Based on Database Design Diagram PDF
-- MySQL 8.0 compatible

-- Drop existing tables if they exist (for clean setup)
DROP TABLE IF EXISTS model_evaluations;
DROP TABLE IF EXISTS indicators;
DROP TABLE IF EXISTS reports;
DROP TABLE IF EXISTS risk_assessments;
DROP TABLE IF EXISTS scan_records;
DROP TABLE IF EXISTS detection_services;
DROP TABLE IF EXISTS datasets;
DROP TABLE IF EXISTS users;

-- 1. Users Table
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('user','admin') NOT NULL DEFAULT 'user',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_email (email),
    INDEX idx_role (role)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Detection Service Table
CREATE TABLE detection_services (
    service_id INT AUTO_INCREMENT PRIMARY KEY,
    model_name VARCHAR(50) NOT NULL,
    version VARCHAR(20) NOT NULL,
    last_updated DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_model_name (model_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. Scan Record Table
CREATE TABLE scan_records (
    record_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    service_id INT NOT NULL,
    channel ENUM('WhatsApp','SMS','Email','URL') NOT NULL,
    sender VARCHAR(100) NULL,
    input_type ENUM('TEXT','URL') NOT NULL,
    content TEXT NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (service_id) REFERENCES detection_services(service_id) ON DELETE CASCADE,
    INDEX idx_user_id (user_id),
    INDEX idx_service_id (service_id),
    INDEX idx_input_type (input_type),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. Risk Assessment Table
CREATE TABLE risk_assessments (
    assessment_id INT AUTO_INCREMENT PRIMARY KEY,
    record_id INT NOT NULL UNIQUE,
    result ENUM('Legitimate','Suspicious') NOT NULL,
    risk_score DECIMAL(5,4) NOT NULL CHECK (risk_score >= 0 AND risk_score <= 1),
    risk_level ENUM('Low','Medium','High') NOT NULL,
    explanation TEXT NOT NULL,
    assessed_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (record_id) REFERENCES scan_records(record_id) ON DELETE CASCADE,
    INDEX idx_record_id (record_id),
    INDEX idx_risk_level (risk_level),
    INDEX idx_result (result)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. Indicator Table
CREATE TABLE indicators (
    indicator_id INT AUTO_INCREMENT PRIMARY KEY,
    record_id INT NOT NULL,
    indicator_type VARCHAR(30) NOT NULL,
    indicator_value VARCHAR(255) NOT NULL,
    detected_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (record_id) REFERENCES scan_records(record_id) ON DELETE CASCADE,
    INDEX idx_record_id (record_id),
    INDEX idx_indicator_type (indicator_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. Report Table
CREATE TABLE reports (
    report_id INT AUTO_INCREMENT PRIMARY KEY,
    record_id INT NOT NULL,
    user_id INT NOT NULL,
    description VARCHAR(255) NOT NULL,
    status ENUM('Pending','Reviewed','Accepted','Rejected') NOT NULL DEFAULT 'Pending',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    reviewed_at DATETIME NULL,
    FOREIGN KEY (record_id) REFERENCES scan_records(record_id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    INDEX idx_record_id (record_id),
    INDEX idx_user_id (user_id),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 7. Dataset Table
CREATE TABLE datasets (
    dataset_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    source VARCHAR(150) NOT NULL,
    approved BOOLEAN NOT NULL DEFAULT FALSE,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 8. Model Evaluation Table
CREATE TABLE model_evaluations (
    evaluation_id INT AUTO_INCREMENT PRIMARY KEY,
    dataset_id INT NOT NULL,
    service_id INT NOT NULL,
    accuracy DECIMAL(5,4) NOT NULL,
    precision_score DECIMAL(5,4) NOT NULL,
    recall DECIMAL(5,4) NOT NULL,
    f1_score DECIMAL(5,4) NOT NULL,
    tp INT NOT NULL,
    fp INT NOT NULL,
    tn INT NOT NULL,
    fn INT NOT NULL,
    evaluated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (dataset_id) REFERENCES datasets(dataset_id) ON DELETE CASCADE,
    FOREIGN KEY (service_id) REFERENCES detection_services(service_id) ON DELETE CASCADE,
    INDEX idx_dataset_id (dataset_id),
    INDEX idx_service_id (service_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
