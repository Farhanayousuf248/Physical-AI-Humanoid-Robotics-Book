#!/usr/bin/env python3
"""
Test script for Project 1: Handwritten Digit Recognition
This script tests the neural network digit classification project end-to-end.
"""

import tensorflow as tf
from tensorflow import keras
import numpy as np
import sys

def test_digit_recognition():
    """Test the digit recognition neural network"""
    print("🧠 Testing Handwritten Digit Recognition Project")
    print("=" * 50)

    try:
        # Step 1: Load MNIST dataset
        print("📥 Loading MNIST dataset...")
        (x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()
        print(f"✅ Dataset loaded: {x_train.shape[0]} training samples, {x_test.shape[0]} test samples")

        # Step 2: Preprocess data
        print("🔄 Preprocessing data...")
        x_train = x_train.astype('float32') / 255.0
        x_test = x_test.astype('float32') / 255.0
        y_train = keras.utils.to_categorical(y_train, 10)
        y_test = keras.utils.to_categorical(y_test, 10)
        x_train = x_train.reshape(-1, 784)
        x_test = x_test.reshape(-1, 784)
        print("✅ Data preprocessing completed")

        # Step 3: Build model
        print("🏗️ Building neural network model...")
        model = keras.Sequential([
            keras.layers.Dense(128, activation='relu', input_shape=(784,)),
            keras.layers.Dropout(0.2),
            keras.layers.Dense(64, activation='relu'),
            keras.layers.Dropout(0.2),
            keras.layers.Dense(10, activation='softmax')
        ])
        model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
        print("✅ Model built and compiled")

        # Step 4: Train model (short training for testing)
        print("🎯 Training model (5 epochs for testing)...")
        history = model.fit(x_train, y_train, epochs=5, batch_size=32,
                          validation_split=0.2, verbose=0)
        print("✅ Model training completed")

        # Step 5: Evaluate model
        print("📊 Evaluating model...")
        test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)
        print(f"✅ Test accuracy: {test_accuracy:.4f}")
        print(f"✅ Test loss: {test_loss:.4f}")
        # Step 6: Test predictions
        print("🔍 Testing predictions on sample images...")
        predictions = model.predict(x_test[:10], verbose=0)

        correct_predictions = 0
        for i in range(10):
            predicted_label = np.argmax(predictions[i])
            true_label = np.argmax(y_test[i])
            if predicted_label == true_label:
                correct_predictions += 1
            print(f"Image {i}: Predicted {predicted_label}, True {true_label}")

        prediction_accuracy = correct_predictions / 10
        print(".1%")

        # Success criteria
        if test_accuracy >= 0.80:  # 80% accuracy threshold
            print("✅ SUCCESS: Model meets accuracy requirements!")
            return True
        else:
            print("❌ FAILURE: Model accuracy below threshold")
            return False

    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_digit_recognition()
    sys.exit(0 if success else 1)