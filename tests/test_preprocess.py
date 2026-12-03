"""
Tests for text preprocessing module.
"""

import pytest
from ml.preprocess import clean_text, preprocess_text, create_tfidf_pipeline


class TestCleanText:
    """Tests for text cleaning."""

    def test_lowercase_conversion(self):
        """Uppercase text should be converted to lowercase."""
        result = clean_text("HELLO WORLD")
        assert result == "hello world"

    def test_url_removal(self):
        """URLs should be removed."""
        result = clean_text("Check out http://example.com for more info")
        assert "http" not in result

    def test_html_tag_removal(self):
        """HTML tags should be removed."""
        result = clean_text("<p>Hello <b>World</b></p>")
        assert result == "hello world"

    def test_special_character_removal(self):
        """Special characters should be removed."""
        result = clean_text("Hello @world! How are you?")
        assert result == "hello world how are you"

    def test_multiple_spaces_removal(self):
        """Multiple spaces should be reduced to one."""
        result = clean_text("Hello    world   test")
        assert result == "hello world test"

    def test_strip_whitespace(self):
        """Leading/trailing whitespace should be removed."""
        result = clean_text("  hello world  ")
        assert result == "hello world"


class TestPreprocessText:
    """Tests for full preprocessing pipeline."""

    def test_preprocess_returns_string(self):
        """Preprocess should return a string."""
        result = preprocess_text("Test message")
        assert isinstance(result, str)

    def test_preprocess_applies_cleaning(self):
        """Preprocess should apply all cleaning steps."""
        result = preprocess_text("HELLO @world!")
        assert result == "hello world"


class TestTFIDFPipeline:
    """Tests for TF-IDF pipeline creation."""

    def test_create_pipeline(self):
        """Pipeline should be created with correct steps."""
        pipeline = create_tfidf_pipeline()
        assert len(pipeline.steps) == 1
        assert pipeline.steps[0][0] == 'tfidf'
