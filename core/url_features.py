"""
URL feature extraction for scam detection.
Analyzes URL structure and components for suspicious patterns.
"""

import re
from typing import Dict, List, Tuple
import tldextract


# Suspicious URL patterns
URL_PATTERNS = {
    'ip_address': r'^https?://\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}',
    'long_url': r'.{100,}',
    'suspicious_tlds': r'\.(xyz|top|tk|ml|ga|cf|gq|pw|cc|ru|cn)(?:/|$|\?|#)',
    'phishing_indicators': r'(@|%40)',
    'redirect': r'(redirect|forward|click|go)\.php',
    'shortened_url': r'(bit\.ly|tinyurl\.com|goo\.gl|t\.co|ow\.ly|is\.gd|v\.gd|rb\.gs)',
    'obfuscated': r'(%[0-9a-f]{2}){3,}',
    'suspicious_words': r'(bank|secure|verify|login|update|account|paypal|amazon|facebook|google)'
}


def extract_url_components(url: str) -> Dict:
    """
    Extract components from URL.

    Args:
        url: Full URL

    Returns:
        dict: URL components
    """
    ext = tldextract.extract(url)
    return {
        'subdomain': ext.subdomain,
        'domain': ext.domain,
        'suffix': ext.suffix,
        'full_domain': f'{ext.subdomain}.{ext.domain}.{ext.suffix}' if ext.subdomain else f'{ext.domain}.{ext.suffix}',
        'path': url.replace(f'https://{ext.subdomain}.{ext.domain}.{ext.suffix}', '').replace(f'http://{ext.subdomain}.{ext.domain}.{ext.suffix}', '').replace(f'{ext.subdomain}.{ext.domain}.{ext.suffix}', ''),
        'url_length': len(url)
    }


def check_url_patterns(url: str) -> List[Dict]:
    """
    Check URL against suspicious patterns.

    Args:
        url: Full URL

    Returns:
        list: List of detected suspicious patterns
    """
    detected = []

    if re.match(URL_PATTERNS['ip_address'], url):
        detected.append({
            'name': 'ip_address',
            'description': 'URL uses IP address instead of domain',
            'weight': 3.0
        })

    if re.search(URL_PATTERNS['long_url'], url):
        detected.append({
            'name': 'long_url',
            'description': 'Unusually long URL',
            'weight': 1.0
        })

    if re.search(URL_PATTERNS['suspicious_tlds'], url):
        detected.append({
            'name': 'suspicious_tld',
            'description': 'URL uses suspicious TLD',
            'weight': 2.5
        })

    if re.search(URL_PATTERNS['phishing_indicators'], url):
        detected.append({
            'name': 'phishing_indicator',
            'description': 'Potential phishing indicator detected',
            'weight': 3.5
        })

    if re.search(URL_PATTERNS['shortened_url'], url):
        detected.append({
            'name': 'shortened_url',
            'description': 'URL uses URL shortener',
            'weight': 2.0
        })

    if re.search(URL_PATTERNS['obfuscated'], url, re.IGNORECASE):
        detected.append({
            'name': 'obfuscated',
            'description': 'URL contains obfuscated characters',
            'weight': 3.0
        })

    return detected


def check_domain_similarity(url: str, known_good_domains: List[str] = None) -> bool:
    """
    Check if URL domain mimics known good domains (typosquatting).

    Args:
        url: Full URL
        known_good_domains: List of trusted domains

    Returns:
        bool: True if domain looks similar to trusted domain
    """
    if not known_good_domains:
        return False

    components = extract_url_components(url)
    domain = components['full_domain'].lower()

    for known in known_good_domains:
        known_lower = known.lower()
        # Check for character substitution
        if len(domain) == len(known_lower):
            differences = sum(1 for a, b in zip(domain, known_lower) if a != b)
            if differences <= 2:
                return True

    return False


def calculate_url_risk_score(features: List[Dict]) -> Tuple[float, List[str]]:
    """
    Calculate risk score based on URL features.

    Args:
        features: List of detected URL features

    Returns:
        tuple: (risk_score, list_of_reasons)
    """
    if not features:
        return 0.0, []

    total_score = 0.0
    reasons = []

    for feature in features:
        score = feature.get('weight', 1.0) * 10
        total_score += score
        reasons.append(feature['description'])

    # Normalize to 0-100 scale
    normalized_score = min(100, total_score)

    return normalized_score, reasons


def analyze_url(url: str) -> Dict:
    """
    Full URL analysis for scam detection.

    Args:
        url: URL to analyze

    Returns:
        dict: Analysis results
    """
    features = check_url_patterns(url)
    score, reasons = calculate_url_risk_score(features)

    return {
        'features': features,
        'score': score,
        'reasons': reasons,
        'is_suspicious': score >= 40
    }
