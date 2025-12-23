# Natural Language Processing: Conversation ki Zuban

**Lead Author: Farhana Yousuf**

## Introduction

NLP ko humain conversation ki tarah samajhte hain. Just like humain ek dusre se baat karte hain, understand karte hain, aur respond karte hain, similarly NLP models text ko read karte hain, meaning extract karte hain, aur useful information provide karte hain. Yeh field AI mein bahut important hai kyunki humain language ka use karte hain communication ke liye.

Imagine aapke dost se baat kar rahe hain: woh kya keh raha hai, kya feel kar raha hai, kya intent hai. NLP bhi aise hi text ko analyze karta hai - sentiment, intent, aur meaning ko samajhta hai.

## Kya hai NLP?

Natural Language Processing ek AI field hai jo humain language ko machines ke liye understandable banata hai. Yeh multiple tasks include karta hai:

- **Text Classification**: Text ko categories mein divide karna
- **Sentiment Analysis**: Text ka mood ya feeling determine karna
- **Named Entity Recognition**: Names, places, dates extract karna
- **Machine Translation**: Ek language se dusri mein translate karna
- **Question Answering**: Questions ka jawab dena

NLP mein traditional aur modern approaches hote hain. Traditional mein rule-based systems, modern mein machine learning aur deep learning.

## Step-by-Step Task: Sentiment Analysis banao

Aaj hum scikit-learn ka use karke ek sentiment analysis model banaenge jo text ko positive ya negative classify karega. Yeh movie reviews ka use karega.

### Step 1: Libraries import karo aur data load karo

```python
import nltk
from nltk.corpus import movie_reviews
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, f1_score
import random

# NLTK data download karo
nltk.download('movie_reviews', quiet=True)

# Movie reviews data load karo
documents = [(list(movie_reviews.words(fileid)), category)
             for category in movie_reviews.categories()
             for fileid in movie_reviews.fileids(category)]

# Data shuffle karo
random.shuffle(documents)

# Features aur labels separate karo
texts = [' '.join(words) for words, label in documents]
labels = [label for words, label in documents]

print(f"Total reviews: {len(texts)}")
print(f"Positive reviews: {labels.count('pos')}")
print(f"Negative reviews: {labels.count('neg')}")
```

### Step 2: Data preprocess karo

```python
# TF-IDF vectorizer banao
vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')

# Text ko vectors mein convert karo
X = vectorizer.fit_transform(texts)

# Labels ko binary mein convert karo (pos=1, neg=0)
y = [1 if label == 'pos' else 0 for label in labels]

print(f"Feature matrix shape: {X.shape}")
```

### Step 3: Model train karo

```python
# Data ko train aur test mein split karo
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Logistic Regression model banao
model = LogisticRegression(random_state=42, max_iter=1000)

# Model ko train karo
model.fit(X_train, y_train)

print("Model trained successfully!")
```

### Step 4: Model evaluate karo

```python
# Test data par predictions karo
y_pred = model.predict(X_test)

# Classification report generate karo
report = classification_report(y_test, y_pred, target_names=['Negative', 'Positive'])
print("Classification Report:")
print(report)

# F1 score calculate karo
f1 = f1_score(y_test, y_pred, average='weighted')
print(f"\nWeighted F1 Score: {f1:.4f}")

# Check if F1 > 0.7
if f1 > 0.7:
    print("✅ F1 score requirement met (>0.7)")
else:
    print("❌ F1 score requirement not met")
```

### Step 5: Sample predictions dekho

```python
# Sample reviews par test karo
sample_reviews = [
    "This movie was absolutely amazing! Great acting and wonderful story.",
    "Terrible movie. Waste of time and money. Don't watch it.",
    "It was okay, nothing special but not bad either.",
    "Outstanding performance by the lead actor. Highly recommended!"
]

# Sample reviews ko vectorize karo
sample_vectors = vectorizer.transform(sample_reviews)

# Predictions karo
sample_predictions = model.predict(sample_vectors)
sample_probabilities = model.predict_proba(sample_vectors)

# Results display karo
for review, pred, prob in zip(sample_reviews, sample_predictions, sample_probabilities):
    sentiment = "Positive" if pred == 1 else "Negative"
    confidence = max(prob)
    print(f"Review: {review[:50]}...")
    print(f"Sentiment: {sentiment} (Confidence: {confidence:.3f})")
    print("-" * 50)
```

## Performance Metrics

NLP models ki performance measure karne ke liye hum use karte hain:

- **Accuracy**: Correct predictions ka percentage
- **Precision**: Positive predictions mein kitne sach much correct
- **Recall**: Actual positives mein kitne correctly identified
- **F1-Score**: Precision aur recall ka harmonic mean

Is task mein humne sentiment analysis model banaya jo movie reviews ko classify karta hai. F1 score >0.7 achieve karne se pata chalta hai ki model reliable hai.

## Kya seekha?

Is chapter mein aapne dekha:
- NLP ka conversation metaphor
- Text preprocessing aur feature extraction
- Sentiment analysis ka implementation
- Model evaluation techniques

NLP modern AI applications ka backbone hai - chatbots, translation, content analysis sab mein use hota hai. Next chapter mein computer vision ke baare mein padhenge.