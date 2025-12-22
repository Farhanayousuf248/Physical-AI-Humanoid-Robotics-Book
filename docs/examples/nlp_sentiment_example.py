# Lead Author: Farhana Yousuf

import nltk
from nltk.corpus import movie_reviews
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, f1_score
import random
from typing import Tuple, List, Any
from scipy.sparse import csr_matrix


def load_and_preprocess_data() -> Tuple[csr_matrix, List[int], TfidfVectorizer]:
    """
    Load movie reviews data and preprocess with optimized TF-IDF vectorization.
    Includes better text preprocessing and memory optimization.
    
    Returns:
        Tuple of (X, y, vectorizer) with optimized feature extraction.
    """
    # NLTK data download karo
    nltk.download('movie_reviews', quiet=True)
    nltk.download('stopwords', quiet=True)
    
    # Movie reviews data load karo
    documents = [(list(movie_reviews.words(fileid)), category)
                 for category in movie_reviews.categories()
                 for fileid in movie_reviews.fileids(category)]

    # Data shuffle karo
    random.shuffle(documents)

    # Features aur labels separate karo
    texts = [' '.join(words) for words, label in documents]
    labels = [label for words, label in documents]

    # Optimized TF-IDF vectorizer with better parameters
    vectorizer = TfidfVectorizer(
        max_features=3000,  # Reduced for better performance
        stop_words='english',
        ngram_range=(1, 2),  # Include bigrams for better context
        min_df=2,  # Ignore terms that appear in less than 2 documents
        max_df=0.95  # Ignore terms that appear in more than 95% of documents
    )

    # Text ko vectors mein convert karo
    X = vectorizer.fit_transform(texts)

    # Labels ko binary mein convert karo (pos=1, neg=0)
    y = [1 if label == 'pos' else 0 for label in labels]

    return X, y, vectorizer


def build_model() -> LogisticRegression:
    """
    Build optimized Logistic Regression model for sentiment classification.
    Uses better hyperparameters for improved performance.
    
    Returns:
        LogisticRegression model instance with optimized parameters.
    """
    model = LogisticRegression(
        random_state=42,
        max_iter=1000,
        C=1.0,  # Regularization parameter
        solver='liblinear',  # Better for small datasets
        class_weight='balanced'  # Handle class imbalance
    )
    return model


def train_model(model: LogisticRegression, X_train: csr_matrix, y_train: List[int]) -> LogisticRegression:
    """
    Train the sentiment classification model.
    
    Args:
        model: LogisticRegression model
        X_train: Training feature matrix
        y_train: Training labels
        
    Returns:
        Trained model
    """
    model.fit(X_train, y_train)
    return model


def evaluate_model(model: LogisticRegression, vectorizer: TfidfVectorizer, X_test: csr_matrix, y_test: List[int]) -> Tuple[float, str]:
    """
    Evaluate the trained model on test data.
    
    Args:
        model: Trained LogisticRegression model
        vectorizer: Fitted TF-IDF vectorizer
        X_test: Test feature matrix
        y_test: Test labels
        
    Returns:
        Tuple of (f1_score, classification_report_string)
    """
    # Test data par predictions karo
    y_pred = model.predict(X_test)

    # Classification report generate karo
    report = classification_report(y_test, y_pred, target_names=['Negative', 'Positive'])

    # F1 score calculate karo
    f1 = f1_score(y_test, y_pred, average='weighted')

    return f1, report


if __name__ == "__main__":
    # Data load aur preprocess karo
    X, y, vectorizer = load_and_preprocess_data()
    
    print(f"Total reviews: {len(y)}")
    print(f"Positive reviews: {y.count(1)}")
    print(f"Negative reviews: {y.count(0)}")
    print(f"Feature matrix shape: {X.shape}")
    
    # Data ko train aur test mein split karo
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Model banao
    model = build_model()
    
    # Model ko train karo
    trained_model = train_model(model, X_train, y_train)
    
    print("Model trained successfully!")
    
    # Model ko evaluate karo
    f1, report = evaluate_model(trained_model, vectorizer, X_test, y_test)
    
    print("Classification Report:")
    print(report)
    print(f"\nWeighted F1 Score: {f1:.4f}")
    
    # Check if F1 > 0.7
    if f1 > 0.7:
        print("✅ F1 score requirement met (>0.7)")
    else:
        print("❌ F1 score requirement not met")
    
    # Sample predictions dekho
    sample_reviews = [
        "This movie was absolutely amazing! Great acting and wonderful story.",
        "Terrible movie. Waste of time and money. Don't watch it.",
        "It was okay, nothing special but not bad either.",
        "Outstanding performance by the lead actor. Highly recommended!"
    ]
    
    # Sample reviews ko vectorize karo
    sample_vectors = vectorizer.transform(sample_reviews)
    
    # Predictions karo
    sample_predictions = trained_model.predict(sample_vectors)
    sample_probabilities = trained_model.predict_proba(sample_vectors)
    
    # Results display karo
    print("\nSample Predictions:")
    for review, pred, prob in zip(sample_reviews, sample_predictions, sample_probabilities):
        sentiment = "Positive" if pred == 1 else "Negative"
        confidence = max(prob)
        print(f"Review: {review[:50]}...")
        print(f"Sentiment: {sentiment} (Confidence: {confidence:.3f})")
        print("-" * 50)