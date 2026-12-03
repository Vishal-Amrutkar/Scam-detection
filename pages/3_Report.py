"""
User Reports page.
Allows users to report suspicious results.
Pure Streamlit — no CSS, no HTML.
"""

import streamlit as st

from components.layout import (
    inject_css,
    page_header,
    back_button,
    track_navigation,
    require_auth,
)
from database.repositories.reports import create_report


# Page config
st.set_page_config(
    page_title="Report Issue - Scam Detection",
    layout="centered",
    initial_sidebar_state="collapsed"
)

inject_css()
track_navigation("pages/3_Report.py")

require_auth()

page_header(
    "Report Issue",
    "Report suspicious results or concerns",
    show_back=True,
    back_target="app.py",
)

# Report form
st.subheader("Submit a Report")
with st.form("report_form"):
    record_id = st.text_input("Scan ID", placeholder="Enter the scan ID you want to report")
    reason = st.text_area(
        "Reason for reporting:",
        height=120,
        placeholder="Please describe why you believe this result is suspicious..."
    )
    submit_report = st.form_submit_button("Submit Report", use_container_width=True)

if submit_report:
    if not record_id.strip() or not reason.strip():
        st.error("Please fill in all fields")
    else:
        try:
            user_id = st.session_state.user['user_id']
            create_report(int(record_id), user_id, reason)
            st.success("Report submitted successfully!")
            st.info("Admin will review your report.")
        except ValueError:
            st.error("Invalid Scan ID")
        except Exception as e:
            st.error(f"Failed to submit report: {str(e)}")
