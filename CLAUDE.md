# Scam Detection System - CLAUDE.md

## Think Before Coding

Don't assume. Don't hide confusion. Surface tradeoffs.

Before implementing:
- State your assumptions explicitly if assumptions are necessary.
- If uncertain, ask.
- If multiple interpretations exist, present them rather than silently choosing one.
- If a simpler approach exists, explain it.
- If something is unclear, stop and ask before implementation.

## Simplicity First

Minimum code that solves the problem. Nothing speculative.

- No features beyond what was asked.
- No abstractions for single-use code.
- No unnecessary flexibility or configurability.
- No unnecessary error handling for impossible scenarios.
- Prefer simple, readable and maintainable code.
- Avoid overengineering.

## Surgical Changes

Touch only what is necessary.

- Do not modify unrelated files.
- Do not refactor working code without a reason.
- Match the existing project coding style.
- Remove imports, variables and functions made unused by your own changes.
- Do not remove existing unrelated code.

Every changed line must directly relate to the requested task.

## Goal-Driven Execution

For every multi-step task:

1. Define the implementation steps.
2. Identify how each step will be verified.
3. Implement the requested functionality.
4. Run the relevant tests.
5. Fix failures before declaring completion.

Use this format:

1. [Step] → Verify: [Expected result]
2. [Step] → Verify: [Expected result]
3. [Step] → Verify: [Expected result]

Do not claim success without verification.

---

## Project-Specific Coding Rules

1. Use pure Python for backend logic.
2. Streamlit must be used only for the user interface.
3. Keep core/, ml/, auth/ and database/ independent of Streamlit wherever possible.
4. Use modular and reusable Python functions.
5. Use parameterised SQL queries for every database operation.
6. Never store plain-text passwords. Use bcrypt.
7. Store database credentials in .env.
8. Never commit .env, raw datasets or trained model binaries.
9. Use pathlib for project file paths.
10. Keep database operations inside database/repositories/.
11. Keep ML training code inside ml/.
12. Keep detection logic inside core/.
13. Keep authentication logic inside auth/.
14. Keep UI components inside components/ and pages/.
15. Do not fetch or open suspicious URLs during analysis.
16. Clearly display that detection results are risk assessments, not guarantees.
17. Use only these result labels: Legitimate and Suspicious.
18. Use only these risk levels: Low, Medium and High.
19. Add tests for important business logic.
20. Do not add functionality outside the six defined modules without approval.

---

## Project Objectives

The Scam Detection System detects potentially fraudulent or suspicious messages and URLs using machine learning and rule-based analysis.

### Six Main Modules

1. **User Authentication** - Registration, login, logout, profile, role-based access
2. **Admin User Management** - View, activate/deactivate users, manage roles
3. **Scam Detection and Analysis** - Text/URL analysis, ML classification, risk scoring
4. **Scan History** - View previous scans, delete individual records
5. **User Reports and Admin Review** - Report suspicious results, admin review workflow
6. **Dataset and Model Management** - Manage datasets, view model metrics and history

---

## Phase Development Plan

### Phase 1 - Review 2 (50% implementation)

Implement these three modules:

1. User Authentication
2. Admin User Management
3. Scam Detection and Analysis

These must work properly with MySQL, the machine learning model and Streamlit.

### Phase 2 - Remaining implementation

Complete:

4. Scan History
5. User Reports and Admin Review
6. Dataset and Model Management

The architecture is prepared so Phase 2 can continue in the same repository without rebuilding or restructuring.

---

## Project Structure

```
scam-detection-system/
│
├── app.py                      # Streamlit entry point
├── config.py                   # Application configuration
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (IGNORED BY GIT)
├── .env.example               # Environment template
├── .gitignore                 # Git ignore rules
├── CLAUDE.md                  # This file
├── README.md                  # Project overview
│
├── database/
│   ├── __init__.py
│   ├── connection.py          # Database connection handling
│   ├── schema.sql             # Database schema definition
│   ├── init_db.py             # Database initialization script
│   ├── seed.py                # Database seeding script
│   │
│   └── repositories/
│       ├── __init__.py
│       ├── users.py           # User repository
│       ├── scans.py           # Scan history repository
│       ├── reports.py         # Reports repository
│       ├── datasets.py        # Datasets repository
│       └── evaluations.py     # Model evaluations repository
│
├── auth/
│   ├── __init__.py
│   ├── hashing.py             # Password hashing utilities
│   ├── service.py             # Authentication service
│   └── guards.py              # Role-based access guards
│
├── ml/
│   ├── __init__.py
│   ├── preprocess.py          # Text preprocessing
│   ├── train.py               # Model training script
│   └── evaluate.py            # Model evaluation
│
├── core/
│   ├── __init__.py
│   ├── text_indicators.py     # Text-based scam indicators
│   ├── url_features.py        # URL feature extraction
│   ├── risk.py                # Risk calculation logic
│   └── detection_service.py   # Main detection orchestration
│
├── components/
│   ├── __init__.py
│   ├── sidebar.py             # Sidebar navigation component
│   ├── auth_forms.py          # Authentication form components
│   └── result_card.py         # Detection result display
│
├── pages/
│   ├── 1_Analyse.py           # Scam detection page
│   ├── 2_History.py           # Scan history page
│   ├── 3_Report.py            # Report submission page
│   ├── 4_Admin_Users.py       # User management page
│   ├── 5_Admin_Reports.py     # Report review page
│   └── 6_Admin_Model.py       # Model management page
│
├── data/
│   ├── raw/
│   │   └── .gitkeep           # Raw datasets (keep this file)
│   └── processed/
│       └── .gitkeep           # Processed datasets
│
├── models/
│   └── .gitkeep               # Trained models (keep this file)
│
└── tests/
    ├── __init__.py
    ├── conftest.py            # Pytest configuration
    ├── test_auth.py           # Authentication tests
    ├── test_preprocess.py     # Preprocessing tests
    ├── test_detection.py      # Detection service tests
    ├── test_url_features.py   # URL feature tests
    ├── test_risk.py           # Risk calculation tests
    └── test_repositories.py   # Repository tests
```

---

## Database Schema

The project uses MySQL with the following tables:

1. **users** - User accounts with roles (user/admin)
2. **scans** - Record of all detection scans
3. **risk_assessments** - Detailed risk analysis for each scan
4. **reports** - User-submitted reports on results
5. **datasets** - Available training datasets
6. **indicators** - Scam indicators with weights
7. **model_evaluations** - Model performance history

---

## Development Commands

### Setup

```bash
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
```

### Running the Application

```bash
# Start Streamlit app
streamlit run app.py
```

### Testing

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_auth.py

# With coverage
pytest --cov=. --cov-report=html
```

### Model Training

```bash
# Train and save the model
python -m ml.train
```

---

## Security Rules

1. Database credentials are stored in `.env` (never committed)
2. Passwords are hashed using bcrypt
3. SQL queries use parameterized statements
4. URLs are analyzed without opening them
5. All secrets are managed through environment variables

---

## Technology Stack

- **Backend**: Python 3.11
- **Frontend**: Streamlit
- **Database**: MySQL
- **ML**: Scikit-learn, Pandas, NumPy
- **Testing**: pytest
- **Security**: bcrypt, python-dotenv
- **URL Analysis**: tldextract
- **Model Storage**: Joblib
