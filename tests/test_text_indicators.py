"""
Tests for text indicators module.
"""

import pytest
from core.text_indicators import extract_text_indicators, analyze_text


class TestExtractTextIndicators:
    """Tests for text indicator extraction."""

    def test_extract_empty_text(self):
        """Empty text should return no indicators."""
        result = extract_text_indicators("")
        assert result == []

    def test_extract_urgent_language(self):
        """Urgent language should be detected."""
        result = extract_text_indicators("Act now! Limited time offer!")
        assert any(r['name'] == 'urgent_language' for r in result)

    def test_extract_financial_request(self):
        """Financial requests should be detected."""
        result = extract_text_indicators("Send money to this account number")
        assert any(r['name'] == 'financial_request' for r in result)

    def test_extract_prize_giveaway(self):
        """Prize claims should be detected."""
        result = extract_text_indicators("Congratulations! You have won a prize!")
        assert any(r['name'] == 'prize_giveaway' for r in result)


class TestAnalyzeText:
    """Tests for full text analysis."""

    def test_analyze_legitimate_text(self):
        """Legitimate text should have low risk."""
        result = analyze_text("Hello, how are you doing today?")
        assert result['score'] < 40
        assert result['is_suspicious'] is False

    def test_analyze_suspicious_text(self):
        """Suspicious text should have high risk."""
        suspicious = "URGENT! You have won $1,000,000! Send bank account details immediately!"
        result = analyze_text(suspicious)
        assert result['is_suspicious'] is True
