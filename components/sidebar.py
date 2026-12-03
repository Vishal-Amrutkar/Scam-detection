"""
Sidebar navigation component.
Deprecated — all navigation is now handled through dashboard menu buttons.
Kept empty so no stale imports break the app.
"""

import streamlit as st


def render_sidebar():
    """No-op: sidebar has been removed. Navigation lives in dashboard menus."""
    pass


def render_page_header(title: str, subtitle: str = None):
    """No-op: page headers are handled by components/layout.py."""
    pass
