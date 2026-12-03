"""
Detection service for Scam Detection System.
Orchestrates the detection process using ML model and rule-based analysis.
"""

import os
import joblib
from typing import Dict, List, Tuple
from pathlib import Path

from core.text_indicators import analyze_text
from core.url_features import analyze_url
from core.risk import calculate_risk_score, categorize_risk, explain_risk


class DetectionService:
    """Service for scam detection using ML and rule-based analysis."""

    def __init__(self, model_path=None):
        """
        Initialize detection service.

        Args:
            model_path: Path to trained ML model (default: models/text_pipeline.joblib)
        """
        if model_path is None:
            model_path = os.getenv('MODEL_PATH', 'models/text_pipeline.joblib')

        self.model_path = Path(model_path)
        self.model = None

        if self.model_path.exists():
            self.model = joblib.load(self.model_path)

    def detect_text(self, text: str) -> Dict:
        """
        Detect scam in text content.

        Args:
            text: Text content to analyze

        Returns:
            dict: Detection results
        """
        # Rule-based analysis
        text_analysis = analyze_text(text)
        rule_score = text_analysis['score']

        # ML-based analysis
        ml_confidence = 0.0
        ml_result = None

        if self.model:
            try:
                prediction = self.model.predict([text])[0]
                probability = self.model.predict_proba([text])[0]
                ml_result = 'suspicious' if prediction == 1 else 'legitimate'
                ml_confidence = probability[1] * 100 if prediction == 1 else probability[0] * 100
            except Exception:
                ml_confidence = 0.0
                ml_result = 'legitimate'

        # Combine scores
        combined_score = calculate_risk_score(ml_confidence, rule_score)
        risk_level = categorize_risk(combined_score)
        detection_result = 'legitimate' if risk_level == 'low' else 'suspicious'

        # Combine indicators
        indicators = text_analysis['indicators']
        for indicator in indicators:
            indicator['type'] = 'text'

        return {
            'content': text[:200] + '...' if len(text) > 200 else text,
            'content_type': 'text',
            'scan_result': detection_result,
            'risk_level': risk_level,
            'confidence_score': round(combined_score, 2),
            'ml_confidence': round(ml_confidence, 2),
            'rule_based_score': round(rule_score, 2),
            'detected_indicators': indicators,
            'ml_result': ml_result,
            'explanation': explain_risk(risk_level, indicators)
        }

    def detect_url(self, url: str) -> Dict:
        """
        Detect scam in URL.

        Args:
            url: URL to analyze

        Returns:
            dict: Detection results
        """
        # URL feature analysis
        url_analysis = analyze_url(url)
        rule_score = url_analysis['score']

        # ML-based analysis (for URL text analysis)
        ml_confidence = 0.0
        ml_result = None

        if self.model:
            try:
                prediction = self.model.predict([url])[0]
                probability = self.model.predict_proba([url])[0]
                ml_result = 'suspicious' if prediction == 1 else 'legitimate'
                ml_confidence = probability[1] * 100 if prediction == 1 else probability[0] * 100
            except Exception:
                ml_confidence = 0.0
                ml_result = 'legitimate'

        # Combine scores
        combined_score = calculate_risk_score(ml_confidence, rule_score)
        risk_level = categorize_risk(combined_score)
        detection_result = 'legitimate' if risk_level == 'low' else 'suspicious'

        # Combine indicators
        indicators = url_analysis['features']
        for indicator in indicators:
            indicator['type'] = 'url'

        return {
            'content': url,
            'content_type': 'url',
            'scan_result': detection_result,
            'risk_level': risk_level,
            'confidence_score': round(combined_score, 2),
            'ml_confidence': round(ml_confidence, 2),
            'rule_based_score': round(rule_score, 2),
            'detected_indicators': indicators,
            'ml_result': ml_result,
            'explanation': explain_risk(risk_level, indicators)
        }

    def detect(self, content: str, content_type: str = 'text') -> Dict:
        """
        Detect scam in content.

        Args:
            content: Content to analyze
            content_type: 'text' or 'url'

        Returns:
            dict: Detection results
        """
        if content_type == 'url':
            return self.detect_url(content)
        else:
            return self.detect_text(content)


# Global detection service instance
_detection_service = None


def get_detection_service() -> DetectionService:
    """
    Get or create the global detection service instance.

    Returns:
        DetectionService: Detection service instance
    """
    global _detection_service
    if _detection_service is None:
        _detection_service = DetectionService()
    return _detection_service
