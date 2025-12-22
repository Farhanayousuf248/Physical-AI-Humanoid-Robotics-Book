# Lead Author: Farhana Yousuf

import cv2
import numpy as np
import urllib.request
import os
from typing import Tuple, List, Any


def load_and_preprocess_data(image_path: str = "sample_image.jpg") -> Tuple[np.ndarray, np.ndarray]:
    """
    Load image and preprocess for face detection with better error handling.
    
    Args:
        image_path: Path to the image file
        
    Returns:
        Tuple of (original_image, grayscale_image)
        
    Raises:
        ValueError: If image cannot be loaded or processed
    """
    # Sample image URL (group photo with faces)
    image_url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg"
    
    # Image download karo with error handling
    try:
        if not os.path.exists(image_path):
            urllib.request.urlretrieve(image_url, image_path)
            print("Sample image downloaded successfully!")
        else:
            print("Sample image already exists!")
    except Exception as e:
        raise ValueError(f"Failed to download image: {e}")
    
    # Image load karo with validation
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError(f"Could not load image from {image_path}")
    
    # Validate image properties
    if image.size == 0:
        raise ValueError("Loaded image is empty")
    if len(image.shape) != 3:
        raise ValueError(f"Expected 3D image, got shape {image.shape}")
    
    # Color image ko grayscale mein convert karo
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Optional: Gaussian blur apply karo for noise reduction
    gray = cv2.GaussianBlur(gray, (3, 3), 0)
    
    return image, gray


def build_model() -> cv2.CascadeClassifier:
    """
    Load Haar cascade classifier for face detection with validation.
    
    Returns:
        Loaded CascadeClassifier for frontal faces
        
    Raises:
        ValueError: If cascade cannot be loaded
    """
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)
    if face_cascade.empty():
        raise ValueError(f"Could not load Haar cascade classifier from {cascade_path}")
    return face_cascade


def detect_faces(cascade: cv2.CascadeClassifier, gray_image: np.ndarray, 
                scale_factor: float = 1.05, min_neighbors: int = 4, 
                min_size: Tuple[int, int] = (25, 25)) -> np.ndarray:
    """
    Detect faces in the grayscale image with optimized parameters.
    
    Args:
        cascade: Loaded Haar cascade classifier
        gray_image: Grayscale image for detection
        scale_factor: Scale factor for detection (optimized for accuracy)
        min_neighbors: Minimum neighbors for detection (optimized for precision)
        min_size: Minimum face size (optimized for small faces)
        
    Returns:
        Array of detected face bounding boxes (x, y, w, h)
    """
    faces = cascade.detectMultiScale(
        gray_image,
        scaleFactor=scale_factor,
        minNeighbors=min_neighbors,
        minSize=min_size,
        flags=cv2.CASCADE_SCALE_IMAGE
    )
    return faces


def evaluate_detection(faces: np.ndarray, image_shape: Tuple[int, int, int]) -> Tuple[bool, str]:
    """
    Evaluate face detection results.
    
    Args:
        faces: Detected face bounding boxes
        image_shape: Shape of original image (height, width, channels)
        
    Returns:
        Tuple of (is_successful, status_message)
    """
    height, width = image_shape[:2]
    
    if len(faces) == 0:
        return False, "No faces detected"
    
    bounding_boxes_valid = True
    for i, (x, y, w, h) in enumerate(faces):
        # Basic validation: coordinates should be within image bounds
        if x < 0 or y < 0 or x + w > width or y + h > height:
            bounding_boxes_valid = False
        if w <= 0 or h <= 0:
            bounding_boxes_valid = False
    
    if bounding_boxes_valid:
        return True, f"Face detection successful: {len(faces)} faces detected with valid bounding boxes"
    else:
        return False, "Bounding box validation failed"


if __name__ == "__main__":
    print("OpenCV version:", cv2.__version__)
    
    # Model banao
    face_cascade = build_model()
    print("Face cascade loaded successfully!")
    
    # Data load aur preprocess karo
    image, gray = load_and_preprocess_data()
    print(f"Image loaded successfully! Shape: {image.shape}")
    print("Image converted to grayscale")
    
    # Faces detect karo
    faces = detect_faces(face_cascade, gray)
    print(f"Number of faces detected: {len(faces)}")
    
    # Detected faces ke coordinates print karo
    for i, (x, y, w, h) in enumerate(faces):
        print(f"Face {i+1}: x={x}, y={y}, width={w}, height={h}")
    
    # Evaluate detection
    success, message = evaluate_detection(faces, image.shape)
    if success:
        print("✅ " + message)
    else:
        print("❌ " + message)
    
    # Results visualize karo (save image)
    image_with_faces = image.copy()
    for (x, y, w, h) in faces:
        cv2.rectangle(image_with_faces, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.putText(image_with_faces, 'Face', (x, y-10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
    
    output_path = "detected_faces.jpg"
    cv2.imwrite(output_path, image_with_faces)
    print(f"Results saved to: {output_path}")