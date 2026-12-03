"""
Application configuration.
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

# Database configuration
DATABASE_CONFIG = {
    'host': os.getenv('DATABASE_HOST', 'localhost'),
    'port': int(os.getenv('DATABASE_PORT', 3306)),
    'database': os.getenv('DATABASE_NAME', 'scam_detection'),
    'user': os.getenv('DATABASE_USER', 'root'),
    'password': os.getenv('DATABASE_PASSWORD', '')
}

# Streamlit configuration
STREAMLIT_CONFIG = {
    'server': {
        'headless': os.getenv('STREAMLIT_SERVER_HEADLESS', 'true').lower() == 'true',
        'port': int(os.getenv('STREAMLIT_SERVER_PORT', 8501)),
    }
}

# Model configuration
MODEL_PATH = os.getenv('MODEL_PATH', str(BASE_DIR / 'models' / 'text_pipeline.joblib'))

# Data directories
DATA_RAW_DIR = BASE_DIR / 'data' / 'raw'
DATA_PROCESSED_DIR = BASE_DIR / 'data' / 'processed'
MODELS_DIR = BASE_DIR / 'models'

# Security settings
SESSION_SECRET_KEY = os.getenv('SESSION_SECRET_KEY', 'dev-secret-key-change-in-production')

# Risk thresholds
RISK_THRESHOLDS = {
    'low': 0,
    'medium': 40,
    'high': 70
}
