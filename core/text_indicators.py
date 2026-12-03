"""
Text-based scam indicator extraction.
Analyzes text content for common scam patterns.
"""

import re
from typing import Dict, List, Tuple


# Scam indicator patterns with weights
TEXT_PATTERNS = {
    'urgent_language': {
        'patterns': [r'\b(urgent|immediately|instantly|act now|limited time)\b',
                     r'[^\.!\?]{0,50}\b(hurry|don\'?t miss|last chance|final notice)\b'],
        'weight': 2.0,
        'description': 'Urgent or time-sensitive language'
    },
    'financial_request': {
        'patterns': [r'\b(money|cash|bank account|wire transfer|paypal)\b',
                     r'\b(account number|routing number|credit card)\b'],
        'weight': 3.0,
        'description': 'Financial information requests'
    },
    'prize_giveaway': {
        'patterns': [r'\b(won|winner|prize|lottery|sweepstakes|jackpot)\b',
                     r'\b(congratulations|you have won)\b'],
        'weight': 2.5,
        'description': 'Prize or lottery claims'
    },
    'security_request': {
        'patterns': [r'\b(password|pin|security code|cvv)\b',
                     r'\b(verify|authenticate|confirm identity)\b'],
        'weight': 3.0,
        'description': 'Security credential requests'
    },
    'suspicious_links': {
        'patterns': [r'http[s]?://[^\s]+', r'\bbit\.ly|tinyurl|goo\.gl|t\.co\b'],
        'weight': 1.5,
        'description': 'URL shorteners or suspicious links'
    },
    'generic_greeting': {
        'patterns': [r'\b(dear customer|dear user|dear member)\b',
                     r'^(hi|hello|Greetings) (there|friend)\b'],
        'weight': 1.0,
        'description': 'Generic impersonal greetings'
    },
    'threats_intimidation': {
        'patterns': [r'\b(final warning|legal action|court order|arrest)\b',
                     r'\b(lose your job|account closed|suspended)\b'],
        'weight': 2.5,
        'description': 'Threatening or intimidating language'
    },
    'unusual_phrases': {
        'patterns': [r'\b(god bless|prayer|miracle|secret|confidential)\b',
                     r'\b(only for you|exclusive offer)\b'],
        'weight': 1.5,
        'description': 'Unusual or manipulative phrases'
    }
}


def extract_text_indicators(text: str) -> List[Dict]:
    """
    Extract text-based indicators from content.

    Args:
        text: Text content to analyze

    Returns:
        list: List of detected indicators with details
    """
    indicators = []
    text_lower = text.lower()

    for indicator_name, config in TEXT_PATTERNS.items():
        for pattern in config['patterns']:
            matches = re.findall(pattern, text_lower, re.IGNORECASE)
            if matches:
                indicators.append({
                    'name': indicator_name,
                    'type': 'text',
                    'description': config['description'],
                    'weight': config['weight'],
                    'matches': len(matches)
                })
                break  # Only count indicator once per category

    return indicators


def calculate_text_risk_score(indicators: List[Dict]) -> Tuple[float, List[str]]:
    """
    Calculate risk score based on text indicators.

    Args:
        indicators: List of detected text indicators

    Returns:
        tuple: (risk_score, list_of_reasons)
    """
    if not indicators:
        return 0.0, []

    total_score = 0.0
    reasons = []

    for indicator in indicators:
        score = indicator.get('weight', 1.0) * indicator.get('matches', 1)
        total_score += score
        reasons.append(f"{indicator['description']}: {indicator['matches']} match(es)")

    # Normalize to 0-100 scale
    normalized_score = min(100, total_score * 5)

    return normalized_score, reasons


def analyze_text(text: str) -> Dict:
    """
    Full text analysis for scam indicators.

    Args:
        text: Text content to analyze

    Returns:
        dict: Analysis results
    """
    indicators = extract_text_indicators(text)
    score, reasons = calculate_text_risk_score(indicators)

    return {
        'indicators': indicators,
        'score': score,
        'reasons': reasons,
        'is_suspicious': score >= 40
    }
