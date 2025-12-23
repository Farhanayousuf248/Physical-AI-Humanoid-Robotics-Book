# Lead Author: Farhana Yousuf

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np
from typing import Tuple
import warnings

# Suppress Keras warnings for cleaner output
warnings.filterwarnings('ignore', category=UserWarning, module='keras')


def load_and_preprocess_data() -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Load MNIST dataset and preprocess for neural network training.
    Optimized with proper data types and memory efficiency.
    """
    # Load data
    (x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

    # Normalize and convert to float32 for better performance
    x_train = x_train.astype(np.float32) / 255.0
    x_test = x_test.astype(np.float32) / 255.0

    # Flatten for neural network (optimized reshape)
    x_train = x_train.reshape(-1, 784)
    x_test = x_test.reshape(-1, 784)

    # Convert labels to categorical with proper dtype
    y_train = keras.utils.to_categorical(y_train, 10).astype(np.float32)
    y_test = keras.utils.to_categorical(y_test, 10).astype(np.float32)

    return x_train, y_train, x_test, y_test


def build_model() -> keras.Model:
    """
    Build an optimized neural network model for MNIST classification.
    Uses modern Keras Input layer and optimized architecture.
    """
    # Use Input layer for modern Keras API
    inputs = keras.Input(shape=(784,))

    # Optimized architecture with better regularization
    x = layers.Dense(256, activation='relu')(inputs)
    x = layers.BatchNormalization()(x)  # Added for better training stability
    x = layers.Dropout(0.2)(x)

    x = layers.Dense(128, activation='relu')(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dropout(0.2)(x)

    outputs = layers.Dense(10, activation='softmax')(x)

    model = keras.Model(inputs=inputs, outputs=outputs)

    # Compile with optimized settings
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    return model


def train_model(model: keras.Model, x_train: np.ndarray, y_train: np.ndarray) -> Tuple[tf.keras.callbacks.History, keras.callbacks.EarlyStopping]:
    """
    Train the neural network model with optimized training loop.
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
        epochs=20,  # Increased but early stopping will prevent overfitting
        batch_size=128,  # Larger batch size for better GPU utilization
        validation_split=0.1,  # Smaller validation split for more training data
        callbacks=[early_stopping],
        verbose=1
    )

    return history, early_stopping


def evaluate_model(model: keras.Model, x_test: np.ndarray, y_test: np.ndarray) -> Tuple[float, float, np.ndarray, np.ndarray]:
    """
    Evaluate the trained model on test data with optimized metrics.
    """
    # Evaluate with optimized batch size
    test_loss, test_accuracy = model.evaluate(x_test, y_test, batch_size=128, verbose=0)

    # Get predictions
    predictions = model.predict(x_test, batch_size=128, verbose=0)
    predicted_labels = np.argmax(predictions, axis=1)
    true_labels = np.argmax(y_test, axis=1)

    return test_loss, test_accuracy, predicted_labels, true_labels


if __name__ == "__main__":
    # Load and preprocess data
    x_train, y_train, x_test, y_test = load_and_preprocess_data()

    print(f"Training data shape: {x_train.shape}")
    print(f"Test data shape: {x_test.shape}")

    # Build model
    model = build_model()

    # Train model
    history, early_stopping = train_model(model, x_train, y_train)

    # Evaluate model
    test_loss, test_accuracy, predicted_labels, true_labels = evaluate_model(model, x_test, y_test)

    print(f"Test Accuracy: {test_accuracy:.4f}")
    print(f"Test Loss: {test_loss:.4f}")

    # Check accuracy requirement
    if test_accuracy > 0.95:
        print("✅ Accuracy requirement met (>95%)")
    else:
        print("❌ Accuracy requirement not met")

    # Sample predictions
    print("\nSample Predictions (first 10):")
    for i in range(10):
        status = '✓' if predicted_labels[i] == true_labels[i] else '✗'
        print(f"Image {i+1}: Predicted = {predicted_labels[i]}, True = {true_labels[i]} {status}")