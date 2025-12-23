# Computer Vision: Insan ki Nazar

**Lead Author: Farhana Yousuf**

## Introduction

Computer vision ko humain insan ki nazar ki tarah samajhte hain. Just like humain aankhon se dekh kar cheezein pehchante hain, shapes recognize karte hain, aur environment ko samajhte hain, similarly computer vision systems images aur videos ko analyze karte hain aur useful information extract karte hain. Yeh AI ka ek fascinating area hai jo machines ko "dekhne" ki capability deta hai.

Imagine aapke brain ko: aankhein input deti hain, brain process karta hai, aur aap cheezein pehchan lete hain. Computer vision bhi aise hi kaam karta hai - cameras se input, algorithms process, aur meaningful output.

## Kya hai Computer Vision?

Computer vision ek field hai jo machines ko visual information ko understand karne ki capability deti hai. Yeh multiple tasks include karta hai:

- **Image Classification**: Images ko categories mein classify karna
- **Object Detection**: Images mein objects find karna aur bounding boxes banana
- **Face Recognition**: Chehron ko pehchan kar identities determine karna
- **Image Segmentation**: Images ko meaningful parts mein divide karna
- **Optical Character Recognition**: Text ko images se extract karna

Computer vision mein traditional computer vision (OpenCV, feature extraction) aur modern deep learning approaches (CNNs) dono use hote hain.

## Step-by-Step Task: Face Detection banao

Aaj hum OpenCV ka use karke ek face detection system banaenge. Yeh Haar cascades ka use karega jo pre-trained models hain.

### Step 1: Libraries import karo aur setup karo

```python
import cv2
import numpy as np
import matplotlib.pyplot as plt
import urllib.request
import os

# Haar cascade classifier load karo
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

print("OpenCV version:", cv2.__version__)
print("Face cascade loaded successfully!")
```

### Step 2: Sample image download karo

```python
# Sample image URL (group photo)
image_url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg"

# Image download karo
image_path = "sample_image.jpg"
if not os.path.exists(image_path):
    urllib.request.urlretrieve(image_url, image_path)
    print("Sample image downloaded successfully!")
else:
    print("Sample image already exists!")

# Image load karo
image = cv2.imread(image_path)
if image is None:
    print("Error: Could not load image")
else:
    print(f"Image loaded successfully! Shape: {image.shape}")
```

### Step 3: Image ko grayscale mein convert karo

```python
# Color image ko grayscale mein convert karo (face detection ke liye)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Optional: Gaussian blur apply karo noise reduce karne ke liye
gray = cv2.GaussianBlur(gray, (5, 5), 0)

print("Image converted to grayscale")
```

### Step 4: Faces detect karo

```python
# Face detection parameters
scale_factor = 1.1  # Image pyramid scale factor
min_neighbors = 5   # Minimum neighbors for detection
min_size = (30, 30) # Minimum face size

# Faces detect karo
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=scale_factor,
    minNeighbors=min_neighbors,
    minSize=min_size
)

print(f"Number of faces detected: {len(faces)}")

# Detected faces ke coordinates print karo
for i, (x, y, w, h) in enumerate(faces):
    print(f"Face {i+1}: x={x}, y={y}, width={w}, height={h}")
```

### Step 5: Results visualize karo

```python
# Original image ka copy banao
image_with_faces = image.copy()

# Har detected face par rectangle draw karo
for (x, y, w, h) in faces:
    # Rectangle draw karo
    cv2.rectangle(image_with_faces, (x, y), (x+w, y+h), (255, 0, 0), 2)
    
    # Label add karo
    cv2.putText(image_with_faces, 'Face', (x, y-10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)

# Results display karo using matplotlib
plt.figure(figsize=(12, 6))

# Original image
plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title('Original Image')
plt.axis('off')

# Image with detected faces
plt.subplot(1, 2, 2)
plt.imshow(cv2.cvtColor(image_with_faces, cv2.COLOR_BGR2RGB))
plt.title(f'Detected Faces: {len(faces)}')
plt.axis('off')

plt.tight_layout()
plt.show()

# Results save karo
output_path = "detected_faces.jpg"
cv2.imwrite(output_path, image_with_faces)
print(f"Results saved to: {output_path}")
```

### Step 6: Advanced features (optional)

```python
# Eye detection ke liye cascade load karo
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

# Har face mein eyes detect karo
for (x, y, w, h) in faces:
    # Face region extract karo
    face_roi_gray = gray[y:y+h, x:x+w]
    face_roi_color = image[y:y+h, x:x+w]
    
    # Eyes detect karo
    eyes = eye_cascade.detectMultiScale(face_roi_gray, scaleFactor=1.1, minNeighbors=3)
    
    print(f"Face at ({x},{y}): {len(eyes)} eyes detected")
    
    # Eyes par circles draw karo
    for (ex, ey, ew, eh) in eyes:
        cv2.rectangle(face_roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)

# Updated image save karo
cv2.imwrite("detected_faces_eyes.jpg", image)
print("Image with eyes detection saved!")
```

## Performance aur Limitations

Computer vision systems ki performance depend karti hai:

- **Lighting conditions**: Proper lighting better results deta hai
- **Image quality**: High resolution images better hote hain
- **Face orientation**: Frontal faces easily detect hote hain
- **Occlusion**: Chehre partially covered hone se detection difficult hoti hai

Haar cascades fast hain lekin deep learning models se kam accurate. Modern computer vision mein CNNs use hote hain accuracy improve karne ke liye.

## Kya seekha?

Is chapter mein aapne dekha:
- Computer vision ka insan ki nazar metaphor
- OpenCV ka basic usage
- Haar cascades se face detection
- Image processing fundamentals
- Results visualization techniques

Computer vision self-driving cars, security systems, medical imaging, aur many applications mein use hota hai. Next chapter mein AI ethics ke baare mein padhenge.