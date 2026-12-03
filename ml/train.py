"""
Model training script.
Trains and saves the spam detection model.
"""

import os
import sys
import joblib
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

from ml.preprocess import load_dataset, create_tfidf_pipeline, preprocess_text


def train_model():
    """
    Train the spam detection model and save it.
    """
    # Paths
    data_path = Path(__file__).parent.parent / 'data' / 'raw' / 'SMSSpamCollection'
    model_path = Path(__file__).parent.parent / 'models' / 'text_pipeline.joblib'

    # Load dataset
    print(f"Loading dataset from {data_path}...")
    messages, labels = load_dataset(str(data_path))
    print(f"Loaded {len(messages)} messages")

    # Preprocess messages
    print("Preprocessing messages...")
    messages = [preprocess_text(msg) for msg in messages]

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        messages, labels, test_size=0.2, random_state=42, stratify=labels
    )
    print(f"Training: {len(X_train)}, Testing: {len(X_test)}")

    # Create and train pipeline
    print("Training model...")
    pipeline = Pipeline([
        ('tfidf', create_tfidf_pipeline().named_steps['tfidf']),
        ('clf', LogisticRegression(max_iter=1000, random_state=42))
    ])

    pipeline.fit(X_train, y_train)

    # Evaluate
    print("Evaluating model...")
    y_pred = pipeline.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)

    print(f"\nModel Performance:")
    print(f"  Accuracy:  {accuracy:.4f}")
    print(f"  Precision: {precision:.4f}")
    print(f"  Recall:    {recall:.4f}")
    print(f"  F1 Score:  {f1:.4f}")

    # Save model
    print(f"\nSaving model to {model_path}...")
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, str(model_path))
    print("Model saved successfully!")

    return pipeline


if __name__ == '__main__':
    train_model()
