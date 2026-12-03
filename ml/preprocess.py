"""
Text preprocessing utilities.
Prepares SMS messages for ML analysis.
"""

import re
from typing import List
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline


def clean_text(text: str) -> str:
    """
    Clean and normalize text.

    Args:
        text: Input text

    Returns:
        Cleaned text
    """
    # Convert to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text)

    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)

    # Remove special characters but keep spaces
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text


def preprocess_text(text: str) -> str:
    """
    Apply full preprocessing pipeline.

    Args:
        text: Input text

    Returns:
        Preprocessed text
    """
    return clean_text(text)


def create_tfidf_pipeline() -> Pipeline:
    """
    Create TF-IDF vectorization pipeline.

    Returns:
        sklearn Pipeline with TfidfVectorizer
    """
    return Pipeline([
        ('tfidf', TfidfVectorizer(
            max_features=5000,
            min_df=2,
            max_df=0.95,
            ngram_range=(1, 2),
            stop_words='english'
        ))
    ])


def load_dataset(file_path: str) -> tuple:
    """
    Load SMS spam collection dataset.

    Args:
        file_path: Path to dataset file

    Returns:
        tuple: (messages, labels)
    """
    messages = []
    labels = []

    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            # Dataset format: label \t message
            parts = line.strip().split('\t', 1)
            if len(parts) == 2:
                label, message = parts
                messages.append(message)
                # Convert label: 'ham' -> 0, 'spam' -> 1
                labels.append(1 if label.lower() == 'spam' else 0)

    return messages, labels
