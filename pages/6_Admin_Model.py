"""
Admin Model Management page.
Allows admins to manage datasets and view model metrics.
Pure Streamlit — no CSS, no HTML.
"""

import streamlit as st
import os
from pathlib import Path

from components.layout import (
    inject_css,
    page_header,
    back_button,
    track_navigation,
    require_auth,
)


# Page config
st.set_page_config(
    page_title="Model Management - Scam Detection",
    layout="centered",
    initial_sidebar_state="collapsed"
)

inject_css()
track_navigation("pages/6_Admin_Model.py")

require_auth()

if st.session_state.user.get('role') != 'admin':
    st.error("Access denied. Admin privileges required.")
    st.stop()

page_header(
    "Model Management",
    "Manage datasets and view model performance",
    show_back=True,
    back_target="app.py",
)

# Model info
st.subheader("Current Model")

model_path = Path(__file__).parent.parent / 'models' / 'text_pipeline.joblib'
metrics_path = Path(__file__).parent.parent / 'models' / 'text_metrics.json'

if model_path.exists():
    st.success("Model is trained and ready")
    st.write(f"Model file: {model_path.name}")
    st.write(f"Last modified: {os.path.getmtime(model_path)}")
else:
    st.warning("Model not found. Please train a model.")

# Dataset info
st.subheader("Datasets")
st.info(
    "Dataset management functionality is being developed for Phase 2. "
    "This page will allow you to:"
)
st.markdown("""
- View available datasets
- Activate/deactivate datasets
- View dataset statistics (total records, spam/ham counts)
- Add new datasets
- Train models with selected datasets
- View model performance history
""")
