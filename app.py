"""
Scam Detection System - Main Application
Pure Python/Streamlit entry point.
"""

import streamlit as st
from auth.service import login_user, register_user
from components.layout import inject_css, page_header

# Page configuration
st.set_page_config(
    page_title="Scam Detection System",
    layout="centered",
    initial_sidebar_state="collapsed"
)

inject_css()


def init_session_state():
    """Initialize session state."""
    if 'user' not in st.session_state:
        st.session_state.user = None
    if 'page' not in st.session_state:
        st.session_state.page = 'login'


def login_page():
    """Display login page."""
    inject_css()
    page_header("Sign In", "Welcome back to Scam Detection System", show_back=False)

    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        login_btn = st.form_submit_button("Sign In", use_container_width=True)

        if login_btn:
            if not email or not password:
                st.error("Please enter email and password")
            else:
                try:
                    user = login_user(email, password)
                    st.session_state.user = user
                    st.success("Login successful")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

    if st.button("Create Account", use_container_width=True):
        st.session_state.page = 'register'
        st.rerun()


def register_page():
    """Display registration page."""
    inject_css()
    page_header("Create Account", "Join Scam Detection System", show_back=False)

    with st.form("register_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")

        st.caption(
            "Password rules: at least 8 characters, must start with an alphabet, "
            "and must contain at least one numeric value."
        )
        st.caption(
            "Email rules: must contain @ and .com"
        )

        col1, col2 = st.columns(2)
        with col1:
            register_btn = st.form_submit_button("Register", use_container_width=True)
        with col2:
            back_btn = st.form_submit_button("Back to Sign In", use_container_width=True)

        if register_btn:
            if not name or not email or not password:
                st.error("Please fill in all fields")
            elif password != confirm_password:
                st.error("Passwords do not match")
            else:
                try:
                    user = register_user(name, email, password)
                    st.session_state.user = user
                    st.success("Registration successful")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        if back_btn:
            st.session_state.page = 'login'
            st.rerun()


def dashboard():
    """Display main dashboard after login with role-based menu."""
    inject_css()
    page_header("Dashboard", f"Logged in as {st.session_state.user['name']}", show_back=False)

    st.info(f"Role: {st.session_state.user['role']}")

    st.subheader("Menu")

    # Scam Detection - available for everyone
    if st.button("Scam Detection", use_container_width=True, key="scam_detect"):
        st.switch_page("pages/1_Analyse.py")

    # Role-based menu items
    if st.session_state.user['role'] == 'admin':
        if st.button("User Management", use_container_width=True, key="user_mgmt"):
            st.switch_page("pages/4_Admin_Users.py")

        if st.button("Report Review", use_container_width=True, key="report_review"):
            st.switch_page("pages/5_Admin_Reports.py")

        if st.button("Model Management", use_container_width=True, key="model_mgmt"):
            st.switch_page("pages/6_Admin_Model.py")
    else:
        # Normal user menu
        if st.button("Scan History", use_container_width=True, key="scan_history"):
            st.switch_page("pages/2_History.py")

        if st.button("Report Issue", use_container_width=True, key="report_issue"):
            st.switch_page("pages/3_Report.py")

    st.divider()

    if st.button("Logout", use_container_width=True, key="logout_btn"):
        st.session_state.user = None
        st.session_state.page = 'login'
        st.rerun()


def main():
    """Main application entry point."""
    init_session_state()

    if st.session_state.user:
        dashboard()
    else:
        if st.session_state.page == 'login':
            login_page()
        else:
            register_page()


if __name__ == "__main__":
    main()
