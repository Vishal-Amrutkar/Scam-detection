"""
Result card component for displaying detection results.
"""

import streamlit as st
from core.risk import get_risk_level_label


def result_card(result: dict):
    """
    Display detection result in a card format.

    Args:
        result: Detection result dictionary
    """
    # Determine colors based on risk level
    risk_level = result.get('risk_level', 'low')

    if risk_level == 'low':
        bg_color = '#d4edda'
        text_color = '#155724'
        badge_color = '#28a745'
    elif risk_level == 'medium':
        bg_color = '#fff3cd'
        text_color = '#856404'
        badge_color = '#ffc107'
    else:  # high
        bg_color = '#f8d7da'
        text_color = '#721c24'
        badge_color = '#dc3545'

    # Main result card
    st.markdown(
        f"""
        <div style="padding: 20px; border-radius: 10px; background-color: {bg_color};
                    color: {text_color}; border-left: 5px solid {badge_color};">
            <h3 style="margin-top: 0;">Detection Result</h3>
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <p style="margin: 5px 0;"><strong>Status:</strong>
                       <span style="font-size: 1.2em; font-weight: bold;">{result.get('scan_result', 'unknown').upper()}</span>
                    </p>
                    <p style="margin: 5px 0;"><strong>Risk Level:</strong>
                       <span style="font-size: 1.2em; font-weight: bold;">{get_risk_level_label(risk_level)}</span>
                    </p>
                </div>
                <div style="text-align: right;">
                    <p style="margin: 5px 0;"><strong>Confidence:</strong></p>
                    <p style="font-size: 1.5em; font-weight: bold;">{result.get('confidence_score', 0):.1f}%</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Detailed results
    if result.get('detected_indicators'):
        st.subheader("Detected Indicators")
        for indicator in result['detected_indicators']:
            icon = "⚠️" if indicator.get('type') == 'text' else "🌐"
            st.info(f"{icon} {indicator.get('description', 'Unknown indicator')}")

    # Explanation
    if result.get('explanation'):
        st.subheader("Analysis Summary")
        for explanation in result['explanation']:
            st.write(f"• {explanation}")

    # Disclaimer
    st.markdown(
        """
        <div style="margin-top: 20px; padding: 15px; background-color: #e7f3fe;
                    border-radius: 5px; font-size: 0.9em;">
            <strong>Disclaimer:</strong> This result is a risk assessment based on
            machine learning analysis and rule-based indicators. It is not a guarantee
            and should be used for informational purposes only.
        </div>
        """,
        unsafe_allow_html=True
    )


def history_item_card(scan: dict):
    """
    Display a single scan result in history view.

    Args:
        scan: Scan data dictionary
    """
    risk_level = scan.get('risk_level', 'Low')

    if risk_level == 'Low':
        badge_color = '#28a745'
        result_text = "Legitimate"
    elif risk_level == 'Medium':
        badge_color = '#ffc107'
        result_text = "Suspicious"
    else:  # High
        badge_color = '#dc3545'
        result_text = "Suspicious"

    st.markdown(
        f"""
        <div style="padding: 15px; margin: 10px 0; border-radius: 5px;
                    background-color: #f8f9fa; border: 1px solid #ddd;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <span style="background-color: {badge_color}; color: white;
                                padding: 3px 8px; border-radius: 3px; font-size: 0.8em;">
                        {result_text}
                    </span>
                    <span style="margin-left: 10px; font-size: 0.9em; color: #666;">
                        {scan.get('input_type', 'TEXT')}
                    </span>
                </div>
                <small style="color: #999;">{scan.get('created_at', '')}</small>
            </div>
            <p style="margin: 10px 0 0 0; font-size: 0.9em; overflow: hidden;
                     text-overflow: ellipsis; white-space: nowrap;">
                {scan.get('content', '')[:100]}...
            </p>
            <p style="margin: 5px 0 0 0; font-size: 0.85em; color: #666;">
                Risk: {risk_level.upper()} | Result: {result_text}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
