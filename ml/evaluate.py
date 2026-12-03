"""
Model evaluation utilities.
Evaluates the spam detection model on test data.
"""

import os
import sys
import joblib
import json
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

from ml.preprocess import load_dataset, preprocess_text, create_tfidf_pipeline


def evaluate_model(model_path=None, dataset_path=None):
    """
    Evaluate the trained model.

    Args:
        model_path: Path to saved model (default: models/text_pipeline.joblib)
        dataset_path: Path to dataset (default: data/raw/SMSSpamCollection)

    Returns:
        dict: Evaluation metrics
    """
    if model_path is None:
        model_path = Path(__file__).parent.parent / 'models' / 'text_pipeline.joblib'
    if dataset_path is None:
        dataset_path = Path(__file__).parent.parent / 'data' / 'raw' / 'SMSSpamCollection'

    # Load model
    print(f"Loading model from {model_path}...")
    pipeline = joblib.load(model_path)

    # Load and preprocess data
    print(f"Loading dataset from {dataset_path}...")
    messages, labels = load_dataset(str(dataset_path))
    messages = [preprocess_text(msg) for msg in messages]

    # Make predictions
    print("Making predictions...")
    predictions = pipeline.predict(messages)

    # Calculate metrics
    accuracy = accuracy_score(labels, predictions)
    precision = precision_score(labels, predictions)
    recall = recall_score(labels, predictions)
    f1 = f1_score(labels, predictions)

    metrics = {
        'accuracy': round(accuracy, 4),
        'precision': round(precision, 4),
        'recall': round(recall, 4),
        'f1_score': round(f1, 4)
    }

    print(f"\nEvaluation Results:")
    print(f"  Accuracy:  {metrics['accuracy']}")
    print(f"  Precision: {metrics['precision']}")
    print(f"  Recall:    {metrics['recall']}")
    print(f"  F1 Score:  {metrics['f1_score']}")

    return metrics


def save_metrics_to_file(metrics, output_path=None):
    """
    Save metrics to JSON file.

    Args:
        metrics: Dictionary of metrics
        output_path: Output file path
    """
    if output_path is None:
        output_path = Path(__file__).parent.parent / 'models' / 'text_metrics.json'

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'w') as f:
        json.dump(metrics, f, indent=2)

    print(f"Metrics saved to {output_path}")


if __name__ == '__main__':
    metrics = evaluate_model()
    save_metrics_to_file(metrics)
