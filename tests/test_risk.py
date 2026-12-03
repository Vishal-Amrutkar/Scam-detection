"""
Tests for risk calculation module.
"""

import pytest
from core.risk import calculate_risk_score, categorize_risk, get_risk_level_label


class TestCalculateRiskScore:
    """Tests for risk score calculation."""

    def test_score_between_0_and_100(self):
        """Score should be between 0 and 100."""
        score = calculate_risk_score(50, 50)
        assert 0 <= score <= 100

    def test_score_weighting(self):
        """ML should have higher weight than rule-based."""
        # ML 100, rule 0 -> high score (weighted toward ML)
        score1 = calculate_risk_score(100, 0)
        # ML 0, rule 100 -> lower score
        score2 = calculate_risk_score(0, 100)
        # ML 100, rule 100 -> 100
        score3 = calculate_risk_score(100, 100)

        assert score1 > score2
        assert score3 == 100


class TestCategorizeRisk:
    """Tests for risk level categorization."""

    def test_low_risk(self):
        """Score under 40 should be low risk."""
        assert categorize_risk(39) == 'low'
        assert categorize_risk(0) == 'low'

    def test_medium_risk(self):
        """Score 40-69 should be medium risk."""
        assert categorize_risk(40) == 'medium'
        assert categorize_risk(50) == 'medium'
        assert categorize_risk(69) == 'medium'

    def test_high_risk(self):
        """Score 70+ should be high risk."""
        assert categorize_risk(70) == 'high'
        assert categorize_risk(100) == 'high'


class TestGetRiskLevelLabel:
    """Tests for risk level label formatting."""

    def test_low_label(self):
        """Low risk should return 'Low Risk'."""
        assert get_risk_level_label('low') == 'Low Risk'

    def test_medium_label(self):
        """Medium risk should return 'Medium Risk'."""
        assert get_risk_level_label('medium') == 'Medium Risk'

    def test_high_label(self):
        """High risk should return 'High Risk'."""
        assert get_risk_level_label('high') == 'High Risk'
