"""
Admin User Management Page
Allows admins to view and manage users.
"""

import streamlit as st
from database.repositories.users import get_all_users, update_user_active_status, update_user_role


# Page configuration
st.set_page_config(
    page_title="Admin - User Management",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


def check_admin():
    """Check if user is admin."""
    if 'user' not in st.session_state or not st.session_state.user:
        st.error("Please login to access this page")
        st.stop()

    if st.session_state.user.get('role') != 'admin':
        st.error("Access denied. Admin privileges required.")
        st.stop()


def admin_user_management():
    """Display admin user management page."""
    st.title("User Management")
    st.caption("View and manage registered users")

    st.divider()

    # Get all users
    try:
        users = get_all_users()

        if not users:
            st.info("No users found in the system")
            return

        st.subheader(f"Total Users: {len(users)}")

        # Display users
        for user in users:
            with st.container():
                col1, col2, col3, col4, col5 = st.columns([3, 2, 2, 2, 2])

                with col1:
                    st.write(f"**{user['username']}**")
                    st.caption(user['email'])

                with col2:
                    role_badge = "Admin" if user['role'] == 'admin' else "User"
                    if user['role'] == 'admin':
                        st.info(role_badge)
                    else:
                        st.success(role_badge)

                with col3:
                    status = "Active" if user['is_active'] else "Inactive"
                    if user['is_active']:
                        st.success(status)
                    else:
                        st.error(status)

                with col4:
                    # Toggle active status
                    new_status = not user['is_active']
                    button_label = "Deactivate" if user['is_active'] else "Activate"

                    if st.button(button_label, key=f"status_{user['id']}"):
                        try:
                            update_user_active_status(user['id'], new_status)
                            st.success(f"User {button_label.lower()}d successfully")
                            st.rerun()
                        except Exception as e:
                            st.error(f"Error: {str(e)}")

                with col5:
                    # Change role
                    new_role = "user" if user['role'] == 'admin' else "admin"
                    role_button_label = "Make User" if user['role'] == 'admin' else "Make Admin"

                    # Prevent admin from demoting themselves
                    if user['id'] == st.session_state.user['id']:
                        st.caption("(You)")
                    else:
                        if st.button(role_button_label, key=f"role_{user['id']}"):
                            try:
                                update_user_role(user['id'], new_role)
                                st.success(f"User role changed to {new_role}")
                                st.rerun()
                            except Exception as e:
                                st.error(f"Error: {str(e)}")

                st.divider()

    except Exception as e:
        st.error(f"Error loading users: {str(e)}")


def main():
    """Main function."""
    check_admin()

    # Back button
    col1, col2, col3 = st.columns([1, 4, 1])
    with col1:
        if st.button("← Back"):
            st.switch_page("app.py")

    admin_user_management()


if __name__ == "__main__":
    main()
