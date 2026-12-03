"""
Scan History page.
Displays user's previous scan results using a table format.
Pure Streamlit — no CSS, no HTML.
"""

import streamlit as st

from components.layout import (
    inject_css,
    page_header,
    back_button,
    history_item_card,
    track_navigation,
    require_auth,
)
from database.repositories.scans import get_scans_by_user


# Page config
st.set_page_config(
    page_title="Scan History - Scam Detection",
    layout="centered",
    initial_sidebar_state="collapsed"
)

inject_css()
track_navigation("pages/2_History.py")

require_auth()

page_header(
    "Scan History",
    "View your previous detection results",
    show_back=True,
    back_target="app.py",
)

# Get scans from database
user_id = st.session_state.user['user_id']
scans = get_scans_by_user(user_id)

if not scans:
    st.info("No scan history yet. Use the Analyze page to detect potential scams.")
else:
    # Filter by type
    scan_type_filter = st.selectbox(
        "Filter by type",
        ["All", "TEXT", "URL"],
        key="history_type_filter"
    )

    # Filter scans
    if scan_type_filter == "TEXT":
        filtered_scans = [s for s in scans if s['input_type'] == 'TEXT']
    elif scan_type_filter == "URL":
        filtered_scans = [s for s in scans if s['input_type'] == 'URL']
    else:
        filtered_scans = scans

    st.write(f"Showing {len(filtered_scans)} scan(s)")

    # Display scans as table rows
    for scan in filtered_scans:
        history_item_card(scan)

# Export button
if scans:
    st.divider()
    if st.button("Export History", use_container_width=True):
        st.info("Export functionality coming soon!")
