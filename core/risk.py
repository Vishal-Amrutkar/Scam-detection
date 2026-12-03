"""
Risk calculation module.
Calculates and categorizes risk levels for detected content.
"""

from typing import Dict, List, Tuple


def calculate_risk_score(ml_confidence: float, rule_score: float) -> float:
    """
    Calculate overall risk score from ML and rule-based scores.

    Args:
        ml_confidence: ML model confidence (0-100)
        rule_score: Rule-based analysis score (0-100)

    Returns:
        float: Combined risk score (0-100)
    """
    # Weighted combination: 70% ML, 30% rule-based
    combined_score = (ml_confidence * 0.7) + (rule_score * 0.3)
    return min(100, max(0, combined_score))


def categorize_risk(score: float) -> str:
    """
    Categorize risk level based on score.

    Args:
        score: Risk score (0-100)

    Returns:
        str: Risk level ('low', 'medium', or 'high')
    """
    if score < 40:
        return 'low'
    elif score < 70:
        return 'medium'
    else:
        return 'high'


def get_risk_level_label(risk_level: str) -> str:
    """
    Get display label for risk level.

    Args:
        risk_level: Internal risk level string

    Returns:
        str: Display label
    """
    labels = {
        'low': 'Low Risk',
        'medium': 'Medium Risk',
        'high': 'High Risk'
    }
    return labels.get(risk_level, 'Unknown')


def get_detection_result_label(risk_level: str) -> str:
    """
    Get detection result label based on risk level.

    Args:
        risk_level: Internal risk level string

    Returns:
        str: Detection result ('legitimate' or 'suspicious')
    """
    if risk_level == 'low':
        return 'legitimate'
    else:
        return 'suspicious'


def explain_risk(risk_level: str, indicators: List[Dict]) -> List[str]:
    """
    Generate human-readable risk explanation.

    Args:
        risk_level: Risk level string
        indicators: List of detected indicators

    Returns:
        list: List of explanation strings
    """
    explanations = []

    # General risk explanation
    if risk_level == 'low':
        explanations.append("Content appears legitimate with minimal indicators of scam.")
    elif risk_level == 'medium':
        explanations.append("Content has some suspicious indicators that warrant caution.")
    elif risk_level == 'high':
        explanations.append("Content shows multiple strong indicators of a scam.")

    # Add specific indicator explanations
    for indicator in indicators:
        if indicator.get('type') == 'text':
            explanations.append(f"Text indicator: {indicator.get('name', 'Unknown')}")
        elif indicator.get('type') == 'url':
            explanations.append(f"URL feature: {indicator.get('name', 'Unknown')}")

    return explanations
