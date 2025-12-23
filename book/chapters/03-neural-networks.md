# Neural Networks: Brain ki Imitation

**Lead Author: Farhana Yousuf**

## Introduction

Neural networks ko humain brain ki tarah samajhte hain. Just like humain brain mein neurons ek dusre se connected hote hain aur signals pass karte hain, similarly neural networks mein nodes (neurons) layers mein arrange hote hain aur data ko process karte hain. Yeh concept AI mein revolution laaya hai, kyunki yeh complex patterns ko learn kar sakte hain bina explicit programming ke.

Imagine aapke brain ko: millions of neurons interconnected, har ek input par react karte hain. Neural network bhi aise hi kaam karta hai - input layer se shuru, hidden layers mein process, aur output layer se result.

## Kya hai Neural Network?

Neural network ek machine learning model hai jo humain brain ki structure ko copy karta hai. Yeh multiple layers se bana hota hai:

1. **Input Layer**: Data yahan enter karta hai
2. **Hidden Layers**: Processing yahan hoti hai
3. **Output Layer**: Final prediction yahan se aati hai

Har neuron ek mathematical function hai jo inputs ko weights ke saath multiply karta hai, bias add karta hai, aur activation function apply karta hai.

## Step-by-Step Task: Simple Neural Network banao

Aaj hum TensorFlow ka use karke ek simple neural network banaenge jo handwritten digits ko recognize karega. Yeh MNIST dataset use karega.

### Step 1: Libraries import karo

```python
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np
import matplotlib.pyplot as plt
```

### Step 2: Data load karo

```python
# MNIST dataset load karo
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

# Data ko normalize karo (0-255 se 0-1)
x_train = x_train.astype("float32") / 255
x_test = x_test.astype("float32") / 255

# Images ko flatten karo (28x28 ko 784)
x_train = x_train.reshape(-1, 784)
x_test = x_test.reshape(-1, 784)

# Labels ko one-hot encode karo
y_train = keras.utils.to_categorical(y_train, 10)
y_test = keras.utils.to_categorical(y_test, 10)
```

### Step 3: Model banao

```python
# Simple neural network model
model = keras.Sequential([
    layers.Dense(128, activation='relu', input_shape=(784,)),  # Hidden layer
    layers.Dense(64, activation='relu'),  # Another hidden layer
    layers.Dense(10, activation='softmax')  # Output layer (10 digits)
])

# Model compile karo
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])
```

### Step 4: Model train karo

```python
# Model ko train karo
history = model.fit(x_train, y_train, 
                    epochs=10, 
                    batch_size=32, 
                    validation_split=0.2)
```

### Step 5: Model evaluate karo

```python
# Test data par accuracy check karo
test_loss, test_accuracy = model.evaluate(x_test, y_test)
print(f"Test Accuracy: {test_accuracy:.4f}")
```

### Step 6: Prediction karo

```python
# Sample prediction
predictions = model.predict(x_test[:5])
for i in range(5):
    predicted_label = np.argmax(predictions[i])
    true_label = np.argmax(y_test[i])
    print(f"Predicted: {predicted_label}, True: {true_label}")
```

## Kya seekha?

Is task mein aapne dekha ki neural network kaise kaam karta hai:
- Data preprocessing important hai
- Layers ka structure decide karta hai model ki power
- Training mein epochs aur batch size ka role hota hai
- Accuracy measure karta hai model ki performance

Neural networks complex problems solve karne mein bahut effective hain, lekin yeh computationally expensive bhi hote hain. Next chapter mein deep learning ke baare mein aur details mein jaenge.