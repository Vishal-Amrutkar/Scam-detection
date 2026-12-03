"""
Tests for URL feature extraction module.
"""

import pytest
from core.url_features import extract_url_components, check_url_patterns, analyze_url


class TestExtractURLComponents:
    """Tests for URL component extraction."""

    def test_extract_simple_domain(self):
        """Extract from simple domain URL."""
        result = extract_url_components("https://example.com/path")
        assert result['domain'] == "example"
        assert result['suffix'] == "com"

    def test_extract_subdomain(self):
        """Extract from URL with subdomain."""
        result = extract_url_components("https://www.example.com/path")
        assert result['domain'] == "example"
        assert result['subdomain'] == "www"

    def test_extract_url_length(self):
        """URL length should be calculated."""
        result = extract_url_components("https://example.com/very/long/path")
        assert result['url_length'] > 0


class TestCheckURLPatterns:
    """Tests for URL pattern checking."""

    def test_long_url(self):
        """Long URL should be detected."""
        long_url = "https://example.com/" + "a" * 100
        result = check_url_patterns(long_url)
        assert any(r['name'] == 'long_url' for r in result)

    def test_suspicious_tld(self):
        """Suspicious TLD should be detected."""
        result = check_url_patterns("https://example.xyz/path")
        assert any(r['name'] == 'suspicious_tld' for r in result)

    def test_shortened_url(self):
        """Shortened URL should be detected."""
        result = check_url_patterns("https://bit.ly/abc123")
        assert any(r['name'] == 'shortened_url' for r in result)


class TestAnalyzeURL:
    """Tests for full URL analysis."""

    def test_analyze_safe_url(self):
        """Safe URL should have low score."""
        result = analyze_url("https://example.com")
        assert result['score'] < 40
        assert result['is_suspicious'] is False

    def test_analyze_suspicious_url(self):
        """Suspicious URL should have high score."""
        # URL with suspicious TLD and obfuscation
        suspicious_url = "https://examp1e.xyz/p@th"
        result = analyze_url(suspicious_url)
        assert result['is_suspicious'] is True
