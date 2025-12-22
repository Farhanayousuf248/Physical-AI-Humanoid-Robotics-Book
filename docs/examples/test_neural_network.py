# Lead Author: Farhana Yousuf

import pytest
import numpy as np
from tensorflow import keras
from neural_network_example import load_and_preprocess_data, build_model, evaluate_model


def test_load_and_preprocess_data():
    """Test data loading and preprocessing."""
    x_train, y_train, x_test, y_test = load_and_preprocess_data()

    # Check shapes
    assert x_train.shape[1] == 784  # Flattened
    assert y_train.shape[1] == 10   # One-hot encoded
    assert x_test.shape[1] == 784
    assert y_test.shape[1] == 10

    # Check data types
    assert x_train.dtype == np.float32
    assert y_train.dtype == np.float32

    # Check normalization
    assert np.max(x_train) <= 1.0
    assert np.min(x_train) >= 0.0


def test_build_model():
    """Test model building."""
    model = build_model()

    # Check model type (now Functional due to Input layer)
    assert isinstance(model, keras.Model), "Model should be Keras Model"
    
    # Check input shape
    assert model.input_shape == (None, 784), f"Expected input shape (None, 784), got {model.input_shape}"
    
    # Check output shape
    assert model.output_shape == (None, 10), f"Expected output shape (None, 10), got {model.output_shape}"
    
    # Check layers (now more due to BatchNormalization and Dropout)
    layer_types = [type(layer).__name__ for layer in model.layers]
    expected_layers = ['InputLayer', 'Dense', 'BatchNormalization', 'Dropout', 'Dense', 'BatchNormalization', 'Dropout', 'Dense']
    assert layer_types == expected_layers, f"Expected layers {expected_layers}, got {layer_types}"


def test_evaluate_model():
    """Test model evaluation (using a small trained model for speed)."""
    # Load data
    x_train, y_train, x_test, y_test = load_and_preprocess_data()
    
    # Build and train a minimal model for testing
    model = build_model()
    
    # Train for just 1 epoch on small subset for testing
    model.fit(x_train[:1000], y_train[:1000], epochs=1, batch_size=64, verbose=0)
    
    # Evaluate
    test_loss, test_accuracy, pred_labels, true_labels = evaluate_model(model, x_test[:100], y_test[:100])
    
    # Check return types
    assert isinstance(test_loss, float), f"test_loss should be float, got {type(test_loss)}"
    assert isinstance(test_accuracy, float), f"test_accuracy should be float, got {type(test_accuracy)}"
    assert isinstance(pred_labels, np.ndarray), f"pred_labels should be ndarray, got {type(pred_labels)}"
    assert isinstance(true_labels, np.ndarray), f"true_labels should be ndarray, got {type(true_labels)}"
    
    # Check ranges
    assert 0.0 <= test_accuracy <= 1.0, f"Accuracy should be between 0 and 1, got {test_accuracy}"
    assert test_loss >= 0.0, f"Loss should be non-negative, got {test_loss}"
    
    # Check prediction shapes
    assert pred_labels.shape == (100,), f"Expected pred_labels shape (100,), got {pred_labels.shape}"
    assert true_labels.shape == (100,), f"Expected true_labels shape (100,), got {true_labels.shape}"
    
    # Check prediction values are valid class indices
    assert all(0 <= label <= 9 for label in pred_labels), "Predicted labels should be between 0 and 9"
    assert all(0 <= label <= 9 for label in true_labels), "True labels should be between 0 and 9"