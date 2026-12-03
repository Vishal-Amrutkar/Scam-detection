"""
Admin Report Review page.
Allows admins to review user-submitted reports using a table format.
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
from database.repositories.reports import get_all_reports, update_report_status


# Page config
st.set_page_config(
    page_title="Report Review - Scam Detection",
    layout="centered",
    initial_sidebar_state="collapsed"
)

inject_css()
track_navigation("pages/5_Admin_Reports.py")

require_auth()

if st.session_state.user.get('role') != 'admin':
    st.error("Access denied. Admin privileges required.")
    st.stop()

page_header(
    "Report Review",
    "Review and respond to user reports",
    show_back=True,
    back_target="app.py",
)

# Get reports
reports = get_all_reports()

if not reports:
    st.info("No reports found.")
else:
    status_filter = st.selectbox(
        "Filter by status",
        ["All", "Pending", "Reviewed", "Accepted", "Rejected"],
        key="report_status_filter"
    )

    if status_filter == "All":
        filtered = reports
    else:
        filtered = [r for r in reports if r['status'] == status_filter]

    st.write(f"Showing {len(filtered)} report(s)")

    for report in filtered:
        with st.container():
            col1, col2, col3 = st.columns([3, 2, 2])

            with col1:
                st.write(f"**Report #{report['report_id']}**")
                st.caption(report['description'][:100])

            with col2:
                if report['status'] == 'Pending':
                    st.warning(report['status'])
                elif report['status'] == 'Reviewed':
                    st.info(report['status'])
                elif report['status'] == 'Accepted':
                    st.success(report['status'])
                else:
                    st.error(report['status'])

            with col3:
                new_status = st.selectbox(
                    "Update status",
                    ["Pending", "Reviewed", "Accepted", "Rejected"],
                    index=["Pending", "Reviewed", "Accepted", "Rejected"].index(report['status']),
                    key=f"status_{report['report_id']}",
                )
                if st.button("Save", key=f"save_{report['report_id']}", use_container_width=True):
                    try:
                        update_report_status(report['report_id'], new_status)
                        st.success("Status updated")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Failed to update: {str(e)}")

            st.divider()
