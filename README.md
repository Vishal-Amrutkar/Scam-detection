# Scam Detection System

An MCA academic project that detects potentially fraudulent or suspicious messages and URLs using machine learning and rule-based analysis.

## Features

- **User Authentication** - Secure registration and login with password hashing
- **Admin Management** - User and report management (Phase 2)
- **Text Analysis** - Detect scams in text messages using ML and rules
- **URL Analysis** - Identify suspicious web addresses
- **Risk Assessment** - Low, Medium, High risk levels with confidence scores
- **Scan History** - Track previous detections (Phase 2)
- **Report System** - Report suspicious results to admins (Phase 2)

## Technology Stack

- **Backend**: Python 3.11
- **Frontend**: Streamlit
- **Database**: MySQL
- **Machine Learning**: Scikit-learn, Pandas, NumPy
- **Testing**: pytest

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd scam-detection-system

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env with your configuration

# Initialize database
python -m database.init_db

# Seed initial data (admin user)
python -m database.seed

# Train the model (optional - uses dataset in data/raw/)
python -m ml.train

# Run the application
streamlit run app.py
```

## Project Structure

```
scam-detection-system/
├── app.py                    # Main application entry point
├── config.py                 # Configuration settings
├── requirements.txt          # Python dependencies
├── .env.example             # Environment template
├── .gitignore               # Git ignore rules
├── README.md                # This file
│
├── database/                # Database operations
│   ├── connection.py        # Database connection handling
│   ├── schema.sql           # Database schema
│   ├── init_db.py           # Database initialization
│   ├── seed.py              # Data seeding
│   └── repositories/        # Data access layers
│
├── auth/                    # Authentication
│   ├── hashing.py           # Password hashing (bcrypt)
│   ├── service.py           # Auth service
│   └── guards.py            # Role-based access
│
├── core/                    # Core business logic
│   ├── text_indicators.py   # Text pattern analysis
│   ├── url_features.py      # URL feature extraction
│   ├── risk.py              # Risk calculation
│   └── detection_service.py # Main detection orchestration
│
├── ml/                      # Machine Learning
│   ├── preprocess.py        # Text preprocessing
│   ├── train.py             # Model training
│   └── evaluate.py          # Model evaluation
│
├── components/              # Streamlit UI components
│   ├── sidebar.py           # Navigation sidebar
│   ├── result_card.py       # Result display
│   └── auth_forms.py        # Login/Register forms
│
├── pages/                   # Streamlit pages
│   ├── 1_Analyse.py         # Scam detection
│   ├── 2_History.py         # Scan history
│   ├── 3_Report.py          # Report submission
│   ├── 4_Admin_Users.py     # User management
│   ├── 5_Admin_Reports.py   # Report review
│   └── 6_Admin_Model.py     # Model management
│
├── data/                    # Data files
│   ├── raw/                 # Raw datasets
│   └── processed/           # Processed data
│
├── models/                  # Trained models
│
└── tests/                   # Test suite
```

## Database Schema

The system uses MySQL with the following tables:

- `users` - User accounts (username, email, password_hash, role)
- `scans` - Detection scan history
- `risk_assessments` - Detailed risk analysis
- `reports` - User-submitted reports
- `datasets` - Available training datasets
- `indicators` - Scam indicator definitions
- `model_evaluations` - Model performance history

## Development

### Running Tests

```bash
# Run all tests
pytest

# With coverage
pytest --cov=. --cov-report=html
```

### Model Training

```bash
# Train the model
python -m ml.train

# Evaluate the model
python -m ml.evaluate
```

## Security Notes

- Never commit `.env` files (they're in `.gitignore`)
- Passwords are hashed using bcrypt
- SQL queries use parameterized statements
- URLs are analyzed without opening them

## License

Academic project for MCA degree.
