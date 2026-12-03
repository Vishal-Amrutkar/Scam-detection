"""
Scam Detection and Analysis page.
Allows users to analyze text and URLs for potential scams.
Pure Streamlit — no CSS, no HTML.
"""

import streamlit as st
from core.detection_service import get_detection_service

from components.layout import (
    inject_css,
    page_header,
    back_button,
    result_card,
    track_navigation,
    require_auth,
)


# Page config
st.set_page_config(
    page_title="Analyze Content - Scam Detection",
    layout="centered",
    initial_sidebar_state="collapsed"
)

inject_css()
track_navigation("pages/1_Analyse.py")

require_auth()

page_header(
    "Analyze Content",
    "Detect potential scams in text messages or URLs",
    show_back=True,
    back_target="app.py",
)

# Default detection service
from database.connection import execute_query


def get_or_create_default_service():
    result = execute_query(
        "SELECT service_id FROM detection_services WHERE model_name = %s",
        ('Text Spam Detector',), fetch=True
    )
    if result:
        return result[0][0]
    execute_query(
        "INSERT INTO detection_services (model_name, version, last_updated) VALUES (%s, %s, CURRENT_TIMESTAMP)",
        ('Text Spam Detector', 'v1.0')
    )
    result = execute_query(
        "SELECT service_id FROM detection_services WHERE model_name = %s",
        ('Text Spam Detector',), fetch=True
    )
    return result[0][0]


service_id = get_or_create_default_service()

# Detection mode selection
tab1, tab2 = st.tabs(["Text Analysis", "URL Analysis"])

if tab1:
    st.subheader("Text Analysis")
    with st.form("text_analysis_form"):
        text_input = st.text_area(
            "Enter text to analyze:",
            height=150,
            placeholder="Enter the text message you want to analyze for potential scams..."
        )
        analyze_text_btn = st.form_submit_button("Analyze Text", use_container_width=True)

    if analyze_text_btn:
        if not text_input.strip():
            st.warning("Please enter some text to analyze")
        else:
            with st.spinner("Analyzing..."):
                service = get_detection_service()
                result = service.detect(text_input, content_type='text')
                result_card(result)

                # Save scan to history
                user_id = st.session_state.user['user_id']
                channel = 'SMS'
                input_type = 'TEXT'
                risk_score = result['confidence_score'] / 100.0
                risk_level = result['risk_level'].capitalize()
                result_label = result['scan_result'].capitalize()
                explanation = '. '.join(result.get('explanation', []))
                indicators = [
                    {
                        'indicator_type': ind.get('type', 'text'),
                        'indicator_value': ind.get('description', '')
                    }
                    for ind in result.get('detected_indicators', [])
                ]

                from database.repositories.scans import create_scan
                create_scan(
                    user_id=user_id,
                    service_id=service_id,
                    channel=channel,
                    sender=None,
                    input_type=input_type,
                    content=text_input,
                    result=result_label,
                    risk_score=risk_score,
                    risk_level=risk_level,
                    explanation=explanation,
                    indicators=indicators
                )
                st.success("Scan saved to history")

elif tab2:
    st.subheader("URL Analysis")
    with st.form("url_analysis_form"):
        url_input = st.text_input(
            "Enter URL to analyze:",
            placeholder="https://example.com"
        )
        analyze_url_btn = st.form_submit_button("Analyze URL", use_container_width=True)

    if analyze_url_btn:
        if not url_input.strip():
            st.warning("Please enter a URL to analyze")
        else:
            with st.spinner("Analyzing..."):
                service = get_detection_service()
                result = service.detect(url_input, content_type='url')
                result_card(result)

                # Save scan to history
                user_id = st.session_state.user['user_id']
                channel = 'URL'
                input_type = 'URL'
                risk_score = result['confidence_score'] / 100.0
                risk_level = result['risk_level'].capitalize()
                result_label = result['scan_result'].capitalize()
                explanation = '. '.join(result.get('explanation', []))
                indicators = [
                    {
                        'indicator_type': ind.get('type', 'url'),
                        'indicator_value': ind.get('description', '')
                    }
                    for ind in result.get('detected_indicators', [])
                ]

                from database.repositories.scans import create_scan
                create_scan(
                    user_id=user_id,
                    service_id=service_id,
                    channel=channel,
                    sender=None,
                    input_type=input_type,
                    content=url_input,
                    result=result_label,
                    risk_score=risk_score,
                    risk_level=risk_level,
                    explanation=explanation,
                    indicators=indicators
                )
                st.success("Scan saved to history")
