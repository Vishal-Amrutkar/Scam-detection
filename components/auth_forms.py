"""
Authentication form components.
Provides reusable login and registration forms.
"""

import streamlit as st
from auth.service import register_user, login_user


def login_form():
    """
    Display login form.

    Returns:
        dict: User data if login successful, None otherwise
    """
    st.subheader("Login")

    with st.form("login_form"):
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_password")
        submit = st.form_submit_button("Login")

        if submit:
            if not email or not password:
                st.error("Please enter both email and password")
                return None

            try:
                user = login_user(email, password)
                st.session_state.user = user
                st.success(f"Welcome back, {user['name']}!")
                st.rerun()
                return user
            except ValueError as e:
                st.error(str(e))

    return None


def register_form():
    """
    Display registration form.

    Returns:
        dict: User data if registration successful, None otherwise
    """
    st.subheader("Register")

    with st.form("register_form"):
        name = st.text_input("Full Name", key="reg_name")
        email = st.text_input("Email", key="reg_email")
        password = st.text_input("Password", type="password", key="reg_password")
        confirm_password = st.text_input("Confirm Password", type="password", key="reg_confirm_password")
        submit = st.form_submit_button("Register")

        if submit:
            if not name or not email or not password:
                st.error("Please fill in all fields")
                return None

            if password != confirm_password:
                st.error("Passwords do not match")
                return None

            if len(password) < 6:
                st.error("Password must be at least 6 characters")
                return None

            try:
                user = register_user(name, email, password)
                st.session_state.user = user
                st.success(f"Account created for {user['name']}!")
                st.rerun()
                return user
            except ValueError as e:
                st.error(str(e))

    return None


def logout_button():
    """
    Display logout button.
    """
    if st.button("Logout"):
        if 'user' in st.session_state:
            del st.session_state.user
        st.rerun()
