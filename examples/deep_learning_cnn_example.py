# Lead Author: Farhana Yousuf

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np
from sklearn.metrics import confusion_matrix, classification_report
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Tuple, Any


def load_and_preprocess_data() -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Load MNIST dataset and preprocess for CNN training.
    
    Returns:
        Tuple of (x_train, y_train, x_test, y_test) with normalized and reshaped data.
    """
    # MNIST dataset load karo
    (x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

    # Data ko normalize karo (0-255 se 0-1)
    x_train = x_train.astype("float32") / 255.0
    x_test = x_test.astype("float32") / 255.0

    # Images ko reshape karo CNN ke liye (28x28x1)
    x_train = x_train.reshape(-1, 28, 28, 1)
    x_test = x_test.reshape(-1, 28, 28, 1)

    # Labels ko one-hot encode karo
    y_train = keras.utils.to_categorical(y_train, 10).astype(np.float32)
    y_test = keras.utils.to_categorical(y_test, 10).astype(np.float32)

    return x_train, y_train, x_test, y_test


def build_model() -> keras.Model:
    """
    Build an optimized Convolutional Neural Network model for MNIST classification.
    Uses modern Keras Input layer and improved architecture.
    
    Returns:
        Compiled Keras Model.
    """
    # Use Input layer for modern Keras API
    inputs = keras.Input(shape=(28, 28, 1))
    
    # Optimized CNN architecture
    x = layers.Conv2D(32, (3, 3), activation='relu')(inputs)
    x = layers.BatchNormalization()(x)
    x = layers.MaxPooling2D((2, 2))(x)
    x = layers.Dropout(0.25)(x)
    
    x = layers.Conv2D(64, (3, 3), activation='relu')(x)
    x = layers.BatchNormalization()(x)
    x = layers.MaxPooling2D((2, 2))(x)
    x = layers.Dropout(0.25)(x)
    
    x = layers.Flatten()(x)
    x = layers.Dense(128, activation='relu')(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dropout(0.5)(x)
    
    outputs = layers.Dense(10, activation='softmax')(x)
    
    model = keras.Model(inputs=inputs, outputs=outputs)
    
    # Compile with optimized settings
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model


def train_model(model: keras.Model, x_train: np.ndarray, y_train: np.ndarray) -> Tuple[Any, keras.callbacks.EarlyStopping]:
    """
    Train the CNN model with optimized training parameters.
    
    Args:
        model: Compiled Keras model
        x_train: Training images
        y_train: Training labels
        
    Returns:
        Tuple of (training history, early stopping callback)
    """
    # Early stopping for better training
    early_stopping = keras.callbacks.EarlyStopping(
        monitor='val_loss',
        patience=3,
        restore_best_weights=True,
        verbose=0
    )
    
    # Train with optimized parameters
    history = model.fit(
        x_train, y_train, 
        epochs=15,  # Reduced but with early stopping
        batch_size=128,  # Larger batch size for CNN efficiency
        validation_split=0.1,
        callbacks=[early_stopping],
        verbose=1
    )
    
    return history, early_stopping


def evaluate_model(model: keras.Sequential, x_test: np.ndarray, y_test: np.ndarray) -> Tuple[float, float, np.ndarray, np.ndarray]:
    """
    Evaluate the trained model on test data.
    
    Args:
        model: Trained Keras model
        x_test: Test images
        y_test: Test labels
        
    Returns:
        Tuple of (test_loss, test_accuracy, predicted_labels, true_labels)
    """
    # Test data par performance check karo
    test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)
    
    # Full test set predictions for metrics
    full_predictions = model.predict(x_test, verbose=0)
    full_predicted_labels = np.argmax(full_predictions, axis=1)
    full_true_labels = np.argmax(y_test, axis=1)
    
    return test_loss, test_accuracy, full_predicted_labels, full_true_labels


if __name__ == "__main__":
    # Data load aur preprocess karo
    x_train, y_train, x_test, y_test = load_and_preprocess_data()
    
    print(f"Training data shape: {x_train.shape}")
    print(f"Test data shape: {x_test.shape}")
    
    # Model banao
    model = build_model()
    
    # Model ko train karo
    history = train_model(model, x_train, y_train)
    
    # Model ko evaluate karo
    test_loss, test_accuracy, full_predicted_labels, full_true_labels = evaluate_model(model, x_test, y_test)
    
    print(f"Test Accuracy: {test_accuracy:.4f}")
    print(f"Test Loss: {test_loss:.4f}")
    
    # Check if accuracy > 95% (reasonable for CNN on MNIST)
    if test_accuracy > 0.95:
        print("✅ CNN accuracy requirement met (>95%)")
    else:
        print("❌ CNN accuracy requirement not met")
    
    # Sample predictions
    predictions = model.predict(x_test[:10], verbose=0)
    predicted_labels = np.argmax(predictions, axis=1)
    true_labels = np.argmax(y_test[:10], axis=1)
    
    print("\nSample Predictions:")
    for i in range(10):
        status = '✓' if predicted_labels[i] == true_labels[i] else '✗'
        print(f"Image {i+1}: Predicted = {predicted_labels[i]}, True = {true_labels[i]} {status}")
    
    # Classification report
    print("\nClassification Report:")
    print(classification_report(full_true_labels, full_predicted_labels))