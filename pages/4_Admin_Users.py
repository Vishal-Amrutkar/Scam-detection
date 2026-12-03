"""
Admin User Management page.
Allows admins to view and manage users using a table format.
Pure Streamlit — no CSS, no HTML.
"""

import streamlit as st

from components.layout import (
    inject_css,
    page_header,
    back_button,
    track_navigation,
    require_auth,
    users_table,
)
from database.repositories.users import get_all_users


# Page config
st.set_page_config(
    page_title="User Management - Scam Detection",
    layout="centered",
    initial_sidebar_state="collapsed"
)

inject_css()
track_navigation("pages/4_Admin_Users.py")

require_auth()

if st.session_state.user.get('role') != 'admin':
    st.error("Access denied. Admin privileges required.")
    st.stop()

page_header(
    "User Management",
    "Manage registered users",
    show_back=True,
    back_target="app.py",
)

# Load users
users = get_all_users()

if not users:
    st.info("No users found.")
else:
    users_table(users, st.session_state.user['user_id'])
