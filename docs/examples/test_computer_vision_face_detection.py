# Lead Author: Farhana Yousuf

import pytest
import cv2
import numpy as np
import os
from computer_vision_face_detection import load_and_preprocess_data, build_model, detect_faces, evaluate_detection


def test_load_and_preprocess_data():
    """Test image loading and preprocessing."""
    image, gray = load_and_preprocess_data()
    
    # Check types
    assert isinstance(image, np.ndarray), f"image should be ndarray, got {type(image)}"
    assert isinstance(gray, np.ndarray), f"gray should be ndarray, got {type(gray)}"
    
    # Check shapes
    assert len(image.shape) == 3, f"Color image should have 3 dimensions, got {len(image.shape)}"
    assert len(gray.shape) == 2, f"Gray image should have 2 dimensions, got {len(gray.shape)}"
    assert image.shape[:2] == gray.shape, "Color and gray images should have same spatial dimensions"
    
    # Check data types
    assert image.dtype == np.uint8, f"Image should be uint8, got {image.dtype}"
    assert gray.dtype == np.uint8, f"Gray should be uint8, got {gray.dtype}"
    
    # Check file exists
    assert os.path.exists("sample_image.jpg"), "Sample image should be downloaded"


def test_build_model():
    """Test cascade classifier loading."""
    cascade = build_model()
    
    assert isinstance(cascade, cv2.CascadeClassifier), f"Should be CascadeClassifier, got {type(cascade)}"
    assert not cascade.empty(), "Cascade classifier should not be empty"


def test_detect_faces():
    """Test face detection."""
    # Load data
    image, gray = load_and_preprocess_data()
    
    # Build model
    cascade = build_model()
    
    # Detect faces
    faces = detect_faces(cascade, gray)
    
    # Check return type
    assert isinstance(faces, np.ndarray), f"faces should be ndarray, got {type(faces)}"
    
    # Check shape (should be Nx4 for N detections)
    if len(faces) > 0:
        assert faces.shape[1] == 4, f"Each face should have 4 coordinates, got shape {faces.shape}"
        assert faces.dtype == np.int32, f"Faces should be int32, got {faces.dtype}"


def test_evaluate_detection():
    """Test detection evaluation."""
    # Create mock faces data
    image_shape = (100, 100, 3)
    
    # Test with no faces
    faces_empty = np.array([]).reshape(0, 4)
    success, message = evaluate_detection(faces_empty, image_shape)
    assert not success, "Should fail with no faces"
    assert "No faces detected" in message
    
    # Test with valid faces
    faces_valid = np.array([[10, 10, 30, 30]])  # Valid bounding box
    success, message = evaluate_detection(faces_valid, image_shape)
    assert success, "Should succeed with valid faces"
    assert "successful" in message
    
    # Test with invalid faces (out of bounds)
    faces_invalid = np.array([[90, 90, 20, 20]])  # Extends outside bounds
    success, message = evaluate_detection(faces_invalid, image_shape)
    assert not success, "Should fail with invalid bounding boxes"