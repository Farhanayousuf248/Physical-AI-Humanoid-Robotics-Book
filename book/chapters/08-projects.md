# پراجیکٹس: عملی کاموں سے سیکھیں

**Lead Author: Farhana Yousuf**

## پروجیکٹس کا باغ: AI کے درختوں کو پھل دینا

تصور کریں کہ AI سیکھنا ایک باغبانی ہے جہاں آپ نے مختلف فصلوں (ML, NN, Deep Learning) کی بیج بوئی ہیں۔ اب وقت آگیا ہے کہ آپ ان بیجوں سے پھل نکالیں اور عملی کاموں کے ذریعے اپنی مہارتوں کو آزمائیں۔ یہ پراجیکٹس آپ کے لیے وہ پل ہیں جو نظریہ کو عمل میں بدل دیتے ہیں۔

ہر پراجیکٹ آسان سے مشکل کی طرف ترتیب دیا گیا ہے تاکہ آپ کا اعتماد بتدریج بڑھے۔ آپ ان پراجیکٹس کو مکمل کرتے ہوئے محسوس کریں گے کہ AI سیکھنا کتنا لطف بخش ہے!

## پراجیکٹ 1: ہاتھ سے لکھے ہوئے اعداد کی پہچان (Beginner)

### مقصد
یہ پراجیکٹ آپ کو neural networks اور image classification کا عملی تجربہ دے گا۔ آپ MNIST dataset استعمال کرتے ہوئے ہاتھ سے لکھے ہوئے اعداد (0-9) کی پہچان کرنے والا ماڈل بنائیں گے۔

### سیکھنے کے نتائج
- Neural networks کا عملی استعمال
- Image data preprocessing
- Model training اور evaluation
- Confusion matrix کی تفہیم

### ضرورت مندیں
```python
import tensorflow as tf
from tensorflow import keras
import numpy as np
import matplotlib.pyplot as plt
```

### اقدامات step by step

#### Step 1: Dataset لوڈ کریں
```python
# MNIST dataset لوڈ کریں
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

# Data کی شکل دیکھیں
print(f"Training data shape: {x_train.shape}")
print(f"Test data shape: {x_test.shape}")
```

#### Step 2: Data preprocess کریں
```python
# Images کو normalize کریں (0-255 سے 0-1)
x_train = x_train.astype('float32') / 255.0
x_test = x_test.astype('float32') / 255.0

# Labels کو one-hot encode کریں
y_train = keras.utils.to_categorical(y_train, 10)
y_test = keras.utils.to_categorical(y_test, 10)

# Data کی شکل تبدیل کریں (28x28 سے 784)
x_train = x_train.reshape(-1, 784)
x_test = x_test.reshape(-1, 784)
```

#### Step 3: Neural Network بنائیں
```python
# Model کی تعریف
model = keras.Sequential([
    keras.layers.Dense(128, activation='relu', input_shape=(784,)),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(64, activation='relu'),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(10, activation='softmax')
])

# Model compile کریں
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# Model کا خلاصہ دیکھیں
model.summary()
```

#### Step 4: Model train کریں
```python
# Model train کریں
history = model.fit(x_train, y_train,
                    epochs=10,
                    batch_size=32,
                    validation_split=0.2,
                    verbose=1)
```

#### Step 5: Model evaluate کریں
```python
# Test data پر accuracy چیک کریں
test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)
print(f"Test accuracy: {test_accuracy:.4f}")

# Predictions بنائیں
predictions = model.predict(x_test[:10])

# پہلی 10 predictions دیکھیں
for i in range(10):
    predicted_label = np.argmax(predictions[i])
    true_label = np.argmax(y_test[i])
    print(f"Image {i}: Predicted {predicted_label}, True {true_label}")
```

### چیلنجز
1. Model کی accuracy کو 95% سے اوپر لے جائیں
2. مختلف activation functions آزمائیں
3. Confusion matrix بنائیں اور غلطیوں کا تجزیہ کریں

## پراجیکٹ 2: جذبات کا تجزیہ (Intermediate)

### مقصد
یہ پراجیکٹ آپ کو Natural Language Processing اور machine learning کا عملی تجربہ دے گا۔ آپ movie reviews کا dataset استعمال کرتے ہوئے ایک sentiment analysis model بنائیں گے جو یہ بتائے گا کہ ریویو positive ہے یا negative.

### سیکھنے کے نتائج
- Text preprocessing اور feature extraction
- Classification algorithms کا استعمال
- Model evaluation metrics (precision, recall, F1-score)
- Real-world NLP applications

### ضرورت مندیں
```python
import nltk
from nltk.corpus import movie_reviews
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
import pandas as pd
```

### اقدامات step by step

#### Step 1: Dataset تیار کریں
```python
# NLTK movie reviews download کریں
nltk.download('movie_reviews')

# Data لوڈ کریں
documents = [(list(movie_reviews.words(fileid)), category)
             for category in movie_reviews.categories()
             for fileid in movie_reviews.fileids(category)]

# Shuffle data
import random
random.shuffle(documents)

# Text اور labels الگ الگ کریں
texts = [' '.join(doc) for doc, category in documents]
labels = [1 if category == 'pos' else 0 for doc, category in documents]

print(f"Total reviews: {len(texts)}")
print(f"Positive reviews: {sum(labels)}")
print(f"Negative reviews: {len(labels) - sum(labels)}")
```

#### Step 2: Text preprocessing اور feature extraction
```python
# TF-IDF vectorizer بنائیں
vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')

# Text کو vectors میں تبدیل کریں
X = vectorizer.fit_transform(texts)
y = labels

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"Training samples: {X_train.shape[0]}")
print(f"Test samples: {X_test.shape[0]}")
```

#### Step 3: Model train کریں
```python
# Logistic Regression model
model = LogisticRegression(random_state=42, max_iter=1000)

# Model train کریں
model.fit(X_train, y_train)

print("Model trained successfully!")
```

#### Step 4: Model evaluate کریں
```python
# Predictions
y_pred = model.predict(X_test)

# Classification report
print("Classification Report:")
print(classification_report(y_test, y_pred, target_names=['Negative', 'Positive']))

# Confusion matrix
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))
```

#### Step 5: اپنے text پر ٹیسٹ کریں
```python
# Custom reviews ٹیسٹ کریں
custom_reviews = [
    "This movie was absolutely amazing! The acting was superb and the plot kept me engaged throughout.",
    "What a terrible waste of time. The story made no sense and the acting was horrible.",
    "It was okay, nothing special but not bad either."
]

# Reviews کو vectorize کریں
custom_vectors = vectorizer.transform(custom_reviews)

# Predictions
custom_predictions = model.predict(custom_vectors)

# Results دکھائیں
for review, pred in zip(custom_reviews, custom_predictions):
    sentiment = "Positive" if pred == 1 else "Negative"
    print(f"Review: {review[:50]}...")
    print(f"Sentiment: {sentiment}\n")
```

### چیلنجز
1. Model کی accuracy کو 85% سے اوپر لے جائیں
2. مختلف classification algorithms آزمائیں (SVM, Random Forest)
3. اپنی Urdu reviews کا dataset بنائیں اور ٹرین کریں

## پراجیکٹ 3: چہرہ پہچان سسٹم (Advanced)

### مقصد
یہ پراجیکٹ آپ کو computer vision اور deep learning کا عملی تجربہ دے گا۔ آپ OpenCV اور deep learning کا استعمال کرتے ہوئے ایک چہرہ پہچان سسٹم بنائیں گے جو تصاویر میں چہرے ڈیٹیکٹ کرے اور پہچانے۔

### سیکھنے کے نتائج
- Computer vision pipelines کا ڈیزائن
- OpenCV اور deep learning کا انضمام
- Face detection اور recognition algorithms
- Real-time applications

### ضرورت مندیں
```python
import cv2
import numpy as np
import os
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt
```

### اقدامات step by step

#### Step 1: Dataset تیار کریں
```python
# Haar cascade classifier لوڈ کریں
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Sample images کے لیے function
def detect_faces(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Face detection
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    # Bounding boxes بنائیں
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

    return img, len(faces)

# ٹیسٹ image پر face detection
test_image, num_faces = detect_faces('path/to/your/image.jpg')
print(f"Number of faces detected: {num_faces}")

# Result save کریں
cv2.imwrite('detected_faces.jpg', test_image)
```

#### Step 2: Face recognition کے لیے dataset بنائیں
```python
# Simple face recognition using LBPH
def train_face_recognizer():
    # یہاں آپ اپنے dataset کا path دیں
    data_path = 'faces_dataset/'

    faces = []
    labels = []
    label_dict = {}
    current_label = 0

    # Dataset سے faces extract کریں
    for person_name in os.listdir(data_path):
        person_path = os.path.join(data_path, person_name)
        if os.path.isdir(person_path):
            label_dict[current_label] = person_name

            for image_name in os.listdir(person_path):
                image_path = os.path.join(person_path, image_name)
                img = cv2.imread(image_path)
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

                # Face detect کریں
                faces_rect = face_cascade.detectMultiScale(gray, 1.1, 4)

                if len(faces_rect) > 0:
                    # پہلا face لیں
                    (x, y, w, h) = faces_rect[0]
                    face = gray[y:y+h, x:x+w]
                    face = cv2.resize(face, (100, 100))
                    faces.append(face)
                    labels.append(current_label)

            current_label += 1

    return faces, labels, label_dict

# Dataset train کریں
faces, labels, label_dict = train_face_recognizer()
```

#### Step 3: Face recognition model train کریں
```python
# LBPH face recognizer بنائیں
recognizer = cv2.face.LBPHFaceRecognizer_create()

# Model train کریں
recognizer.train(faces, np.array(labels))

print("Face recognition model trained!")
print(f"Number of people in dataset: {len(label_dict)}")
```

#### Step 4: Real-time face recognition
```python
def recognize_faces_live():
    # Webcam access کریں
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Faces detect کریں
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)

        for (x, y, w, h) in faces:
            # Face extract کریں
            face = gray[y:y+h, x:x+w]
            face = cv2.resize(face, (100, 100))

            # Recognize face
            label, confidence = recognizer.predict(face)

            # Result دکھائیں
            if confidence < 50:  # Low confidence means good match
                name = label_dict.get(label, "Unknown")
                color = (0, 255, 0)  # Green for recognized
            else:
                name = "Unknown"
                color = (0, 0, 255)  # Red for unknown

            # Bounding box اور label بنائیں
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            cv2.putText(frame, f"{name} ({confidence:.1f})", (x, y-10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        # Frame دکھائیں
        cv2.imshow('Face Recognition', frame)

        # 'q' press کرنے پر exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# Live recognition شروع کریں
recognize_faces_live()
```

### چیلنجز
1. اپنے دوستوں کا dataset بنائیں اور recognition کی accuracy چیک کریں
2. Mobile app بنائیں جو camera سے faces recognize کرے
3. Deep learning model (FaceNet) استعمال کرتے ہوئے accuracy بہتر بنائیں

## پراجیکٹس مکمل کرنے کے ٹپس

### شروع کرنے سے پہلے:
1. **ماحول تیار کریں**: سب libraries install کریں اور ٹیسٹ کریں
2. **کوڈ پڑھیں**: ہر لائن سمجھیں کہ کیا کر رہی ہے
3. **چھوٹے چھوٹے کام کریں**: ایک step مکمل کریں پھر اگلے پر جائیں

### مسائل حل کرنے کے لیے:
1. **Error messages پڑھیں**: وہ آپ کو بتاتے ہیں کہ کیا غلط ہے
2. **Google اور Stack Overflow استعمال کریں**: زیادہ تر مسائل پہلے ہی حل ہو چکے ہیں
3. **Debug کریں**: print statements استعمال کرتے ہوئے code کی progress چیک کریں

### سیکھنے کو جاری رکھنے کے لیے:
1. **GitHub دیکھیں**: Open source AI projects سے سیکھیں
2. **Courses لیں**: Coursera, edX پر advanced topics سیکھیں
3. **Community join کریں**: Reddit's r/MachineLearning, Discord servers

یاد رکھیں: AI سیکھنا ایک سفر ہے، نہ کہ منزل۔ یہ پراجیکٹس آپ کے لیے پہلا قدم ہیں، آگے بہت کچھ سیکھنے کو ہے!