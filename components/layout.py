"""
Shared layout utilities for the Scam Detection System.
Pure Python/Streamlit — no CSS, no HTML.
"""

import streamlit as st


NAV_KEY = "_nav_history"


def track_navigation(page_name: str):
    """Record the current page in navigation history so the back button works."""
    if NAV_KEY not in st.session_state:
        st.session_state[NAV_KEY] = []
    history = st.session_state[NAV_KEY]
    if not history or history[-1] != page_name:
        history.append(page_name)
    st.session_state[NAV_KEY] = history


def back_button(target_page: str = None, label: str = "Back"):
    """Render a back button. If target_page is given, navigate there directly."""
    if st.button(label, key=f"back_btn_{target_page or 'history'}", use_container_width=False):
        if target_page:
            st.switch_page(target_page)
        else:
            history = st.session_state.get(NAV_KEY, [])
            if len(history) > 1:
                history.pop()
                prev = history.pop()
                st.session_state[NAV_KEY] = history
                st.switch_page(prev)
            else:
                st.switch_page("app.py")


def inject_css():
    """
    Inject minimal CSS to hide Streamlit's automatic multi-page sidebar
    and the top-right Deploy button. No styling CSS — only removes chrome.
    """
    st.markdown(
        """
        <style>
        [data-testid="stSidebar"] { display: none !important; }
        section[data-testid="stSidebar"] { display: none !important; }
        .stDeployButton { display: none !important; }
        [data-testid="stDeployButton"] { display: none !important; }
        button[kind="secondary"][data-testid="baseButton-deploy"] { display: none !important; }
        .stAppDeployButton { display: none !important; }
        [class*="stDeployButton"] { display: none !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str = None, show_back: bool = True, back_target: str = None):
    """Render a consistent page header with optional back button."""
    if show_back:
        back_button(target_page=back_target, label="Back")

    st.title(title)
    if subtitle:
        st.caption(subtitle)


def require_auth():
    """
    Guard for protected pages. Shows a login card with a Go to Login button
    instead of just a warning, so users can recover after a refresh.
    """
    if 'user' not in st.session_state or st.session_state.user is None:
        st.error("Please login to access this page")
        if st.button("Go to Login", key="go_to_login", use_container_width=True):
            st.switch_page("app.py")
        st.stop()
    return st.session_state.user


def result_card(result: dict):
    """Display a detection result using pure Streamlit components."""
    risk_level = (result.get('risk_level') or 'low').lower()
    scan_result = (result.get('scan_result') or 'legitimate').lower()
    confidence = result.get('confidence_score', 0)

    st.subheader("Detection Result")

    col1, col2, col3 = st.columns(3)
    with col1:
        if scan_result == 'legitimate':
            st.success(f"Status: {scan_result.title()}")
        else:
            st.error(f"Status: {scan_result.title()}")
    with col2:
        if risk_level == 'low':
            st.success(f"Risk Level: {risk_level.title()}")
        elif risk_level == 'medium':
            st.warning(f"Risk Level: {risk_level.title()}")
        else:
            st.error(f"Risk Level: {risk_level.title()}")
    with col3:
        st.metric("Confidence", f"{confidence:.1f}%")

    indicators = result.get('detected_indicators', [])
    if indicators:
        st.subheader("Detected Indicators")
        for ind in indicators:
            icon = "!" if ind.get('type') == 'text' else "link"
            st.info(f"{icon} {ind.get('description', 'Unknown indicator')}")

    explanation = result.get('explanation', [])
    if explanation:
        st.subheader("Analysis Summary")
        for exp in explanation:
            st.write(f"- {exp}")

    st.divider()
    st.caption(
        "Important: This tool provides risk assessments based on pattern analysis. "
        "Results should be used for informational purposes only and are not guarantees of safety."
    )


def history_item_card(scan: dict):
    """Display a single scan result as a table row."""
    risk_level = (scan.get('risk_level') or 'Low').lower()
    result_val = (scan.get('result') or 'Legitimate').lower()

    st.write(f"**{scan.get('input_type', 'TEXT')}** — "
             f"{result_val.title()} — {risk_level.title()}")
    st.caption(scan.get('content', '')[:110])
    st.caption(scan.get('created_at', ''))
    st.divider()


def users_table(users: list, current_user_id: int):
    """
    Display users as a Streamlit table with action buttons per row.
    Pure Python — no HTML/CSS.
    """
    st.write(f"Total users: {len(users)}")

    for user in users:
        with st.container():
            col1, col2, col3, col4 = st.columns([2.5, 2.5, 2, 3])

            with col1:
                st.write(f"**{user['name']}**")
                st.caption(user['email'])

            with col2:
                role = user['role']
                if role == 'admin':
                    st.error("Admin")
                else:
                    st.success("User")

            with col3:
                new_role = 'user' if role == 'admin' else 'admin'
                disabled = (user['user_id'] == current_user_id)
                if st.button(
                    f"Make {'User' if role == 'admin' else 'Admin'}",
                    key=f"role_{user['user_id']}",
                    use_container_width=True,
                    disabled=disabled,
                ):
                    from database.repositories.users import update_user_role
                    try:
                        update_user_role(user['user_id'], new_role)
                        st.success(f"Role updated to {new_role}")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Failed to update role: {str(e)}")

            with col4:
                disabled = (user['user_id'] == current_user_id)
                if st.button(
                    "Delete User",
                    key=f"delete_{user['user_id']}",
                    use_container_width=True,
                    disabled=disabled,
                ):
                    from database.repositories.users import delete_user
                    try:
                        delete_user(user['user_id'])
                        st.success("User deleted")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Failed to delete user: {str(e)}")

            st.divider()

    st.info(
        "You cannot change your own role or delete your own account "
        "to prevent accidental lockout."
    )
