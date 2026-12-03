"""
Tests for detection service.
"""

import pytest
from unittest.mock import patch, MagicMock
from core.detection_service import DetectionService, get_detection_service


class TestDetectionService:
    """Tests for detection service."""

    def test_detect_text_without_model(self):
        """Text detection should work without model (rule-based only)."""
        service = DetectionService(model_path="nonexistent")
        result = service.detect_text("Hello world")

        assert 'scan_result' in result
        assert 'risk_level' in result
        assert 'confidence_score' in result
        assert result['content_type'] == 'text'

    def test_detect_url_without_model(self):
        """URL detection should work without model (rule-based only)."""
        service = DetectionService(model_path="nonexistent")
        result = service.detect_url("https://example.com")

        assert 'scan_result' in result
        assert 'risk_level' in result
        assert result['content_type'] == 'url'

    def test_detect_text_categorizes_risk(self):
        """Risk should be categorized correctly."""
        service = DetectionService(model_path="nonexistent")
        result = service.detect_text("Hello world")

        assert result['risk_level'] in ['low', 'medium', 'high']
        assert result['scan_result'] in ['legitimate', 'suspicious']

    def test_detect_method_routes_correctly(self):
        """Detect method should route to correct handler."""
        service = DetectionService(model_path="nonexistent")

        text_result = service.detect("Hello", content_type='text')
        url_result = service.detect("https://example.com", content_type='url')

        assert text_result['content_type'] == 'text'
        assert url_result['content_type'] == 'url'


class TestGlobalDetectionService:
    """Tests for global detection service instance."""

    def test_get_detection_service(self):
        """Should return detection service instance."""
        service = get_detection_service()
        assert isinstance(service, DetectionService)
