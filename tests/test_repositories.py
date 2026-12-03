"""
Tests for database repositories.
"""

import pytest


class TestUserRepository:
    """Tests for user repository."""

    def test_get_user_by_username_not_found(self):
        """Getting non-existent user should return None."""
        from database.repositories.users import get_user_by_username
        result = get_user_by_username("nonexistent_user_xyz123")
        assert result is None


class TestScanRepository:
    """Tests for scan repository."""

    def test_get_scan_by_id_not_found(self):
        """Getting non-existent scan should return None."""
        from database.repositories.scans import get_scan_by_id
        result = get_scan_by_id(999999)
        assert result is None


class TestRiskRepository:
    """Tests for risk-related functionality."""

    def test_categorize_risk_low(self):
        """Low risk score should be categorized correctly."""
        from core.risk import categorize_risk
        assert categorize_risk(20) == 'low'


class TestDatasetRepository:
    """Tests for dataset repository."""

    def test_get_all_datasets(self):
        """Getting all datasets should return a list."""
        from database.repositories.datasets import get_all_datasets
        result = get_all_datasets()
        assert isinstance(result, list)
