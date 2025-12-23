# Lead Author: Farhana Yousuf

import pytest
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import csr_matrix
from nlp_sentiment_example import load_and_preprocess_data, build_model, evaluate_model


def test_load_and_preprocess_data():
    """Test data loading and preprocessing for NLP sentiment analysis."""
    X, y, vectorizer = load_and_preprocess_data()
    
    # Check types
    assert isinstance(X, csr_matrix), f"X should be csr_matrix, got {type(X)}"
    assert isinstance(y, list), f"y should be list, got {type(y)}"
    assert isinstance(vectorizer, TfidfVectorizer), f"vectorizer should be TfidfVectorizer, got {type(vectorizer)}"
    
    # Check shapes
    assert X.shape[0] > 0, "Should have samples"
    assert X.shape[1] == 3000, f"Expected 3000 features (optimized), got {X.shape[1]}"
    assert len(y) == X.shape[0], "y length should match X rows"
    
    # Check labels
    assert all(label in [0, 1] for label in y), "Labels should be 0 or 1"
    assert 0 in y and 1 in y, "Should have both positive and negative labels"


def test_build_model():
    """Test model building."""
    model = build_model()
    
    assert isinstance(model, LogisticRegression), f"Model should be LogisticRegression, got {type(model)}"
    assert model.random_state == 42, f"Expected random_state 42, got {model.random_state}"
    assert model.max_iter == 1000, f"Expected max_iter 1000, got {model.max_iter}"


def test_evaluate_model():
    """Test model evaluation."""
    # Load data
    X, y, vectorizer = load_and_preprocess_data()
    
    # Split data (simple split for testing)
    from sklearn.model_selection import train_test_split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Build and train model
    model = build_model()
    model.fit(X_train, y_train)
    
    # Evaluate
    f1, report = evaluate_model(model, vectorizer, X_test, y_test)
    
    # Check return types
    assert isinstance(f1, float), f"f1 should be float, got {type(f1)}"
    assert isinstance(report, str), f"report should be str, got {type(report)}"
    
    # Check F1 score range
    assert 0.0 <= f1 <= 1.0, f"F1 score should be between 0 and 1, got {f1}"
    
    # Check report contains expected content
    assert "precision" in report.lower(), "Report should contain precision"
    assert "recall" in report.lower(), "Report should contain recall"
    assert "f1-score" in report.lower(), "Report should contain f1-score"