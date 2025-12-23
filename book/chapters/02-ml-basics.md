# Chapter 2: Machine Learning Basics

**Lead Author: Farhana Yousuf**

## Machine Learning Kya Hai? (What is Machine Learning?)

Hello doston! Chapter 1 mein humne AI ke bare mein jaana. Ab hum Machine Learning (ML) ke andar jaate hain. Machine Learning woh technique hai jiske through computers "learn" karte hain - bina explicitly programmed kiye.

Sochiye ke aap ek naya game khel rahe hain. Pehle aap rules nahi jaante, lekin har baar khel kar aap better hote jaate hain. Yeh "learning from experience" hai. Machine Learning mein bhi yahi hota hai - computers data se learn karte hain aur patterns find karte hain.

### Real-Life Metaphor: Learning to Ride a Bicycle

Machine Learning ko bicycle sikhn jaise sochiye:

1. **Pehle attempt**: Aap girte hain, lekin samajhte hain ke balance important hai
2. **Practice**: Har baar thoda better hote hain
3. **Mastery**: Finally, aap smoothly ride karte hain

Computer bhi aisa hi karta hai:
- Data ko "experiences" ke tor pe use karta hai
- Mistakes se learn karta hai
- Better predictions karta hai

## ML Ke Types (Types of Machine Learning)

Machine Learning ko teen main categories mein divide kiya jaata hai:

### 1. Supervised Learning (Supervised Learning)
Yeh jaise ek teacher-student relationship. Teacher (data) examples deta hai, aur student (model) learn karta hai.

**Examples:**
- Email spam detection
- House price prediction
- Image recognition

**Metaphor**: Teacher jo examples ke saath sikhaata hai. Jaise math mein teacher equations solve karke dikhaata hai, phir students practice karte hain.

### 2. Unsupervised Learning (Unsupervised Learning)
Yeh jaise exploration - koi teacher nahi, sirf data hai aur computer khud patterns find karta hai.

**Examples:**
- Customer segmentation
- Anomaly detection
- Topic modeling

**Metaphor**: Jungle mein explore karna. Aapko pata nahi ke kya milega, lekin aap patterns dekhte hain - jaise different types ke trees aur animals.

### 3. Reinforcement Learning (Reinforcement Learning)
Yeh jaise game khelna - trial aur error se learn karna.

**Examples:**
- Game playing (Chess, Go)
- Robot navigation
- Recommendation systems

**Metaphor**: Dog ko treat se train karna. Good behavior pe reward, bad pe punishment.

Is chapter mein hum supervised learning pe focus karenge, kyunki yeh sabse common hai.

## Linear Regression: Ek Simple Example

Linear Regression sabse basic supervised learning algorithm hai. Yeh predict karta hai ke ek variable ka value kya hoga, based on dusre variables pe.

**Real-Life Example**: Aapke marks aur study hours ka relationship. Jyada study karoge, jyada marks mileinge (generally).

### Step-by-Step Task: House Price Prediction

Hum ek simple model banayenge jo house price predict karega based on area.

**Step 1: Data Collect Karo**
Pehle hume data chahiye. Yeh ek simple dataset hai:

```
Area (sq ft) | Price ($)
1000         | 200,000
1500         | 300,000
2000         | 400,000
2500         | 500,000
```

**Step 2: Relationship Dekho**
Plot karne pe pata chalta hai ke price aur area ka linear relationship hai.

**Step 3: Line Fit Karo**
Hum ek line find karte hain: Price = m * Area + b

**Step 4: Predict Karo**
Naye area ke liye price calculate karo.

### Python Code Example

Yeh code scikit-learn library use karta hai. Pehle install kar lijiye: `pip install scikit-learn matplotlib`

```python
# Import libraries
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Sample data
areas = np.array([1000, 1500, 2000, 2500]).reshape(-1, 1)  # X
prices = np.array([200000, 300000, 400000, 500000])       # y

# Create model
model = LinearRegression()

# Train model
model.fit(areas, prices)

# Make prediction
new_area = np.array([[1800]])
predicted_price = model.predict(new_area)

print(f"1800 sq ft house ka predicted price: ${predicted_price[0]:.0f}")

# Plot the results
plt.scatter(areas, prices, color='blue', label='Actual data')
plt.plot(areas, model.predict(areas), color='red', label='Linear regression line')
plt.xlabel('Area (sq ft)')
plt.ylabel('Price ($)')
plt.title('House Price Prediction')
plt.legend()
plt.show()
```

**Output:**
```
1800 sq ft house ka predicted price: $360000
```

### Code Explanation

1. **Import**: Libraries load karte hain
2. **Data**: X (input) aur y (output) define karte hain
3. **Model**: LinearRegression object banate hain
4. **Fit**: Model ko data pe train karte hain
5. **Predict**: Naye data pe prediction karte hain
6. **Plot**: Results visualize karte hain

## Training aur Testing

Machine Learning mein hum data ko do parts mein divide karte hain:

### Training Data
- Model ko train karne ke liye
- 70-80% data

### Testing Data
- Model ki performance check karne ke liye
- 20-30% data

**Kyuin important hai?** Agar sirf training data pe test karenge, toh model "cheat" kar sakta hai. Testing data se pata chalta hai ke real world mein kaise perform karega.

## Model Evaluation

Model ki accuracy kaise measure karte hain?

### Common Metrics

#### Mean Squared Error (MSE)
- Predictions aur actual values ke differences ka square ka average
- Lower MSE better hai

#### R-squared (R²)
- Model kitna variance explain karta hai (0-1)
- 1.0 means perfect fit

### Overfitting aur Underfitting

**Overfitting**: Model training data pe bahut accurate, lekin new data pe fail
- Jaise student jo sirf textbook yaad karta hai, exam mein fail

**Underfitting**: Model na training na testing pe accurate
- Jaise student jo kuch nahi padhta

**Balanced Model**: Good performance dono pe

## Common Algorithms

### Regression Algorithms
- Linear Regression (continuous values)
- Polynomial Regression (non-linear relationships)

### Classification Algorithms
- Logistic Regression (yes/no predictions)
- Decision Trees (if-then rules)
- Random Forest (multiple decision trees)

### Clustering Algorithms
- K-Means (groups banane)
- Hierarchical Clustering (tree structure)

## Practical Tips

1. **Data Quality**: Clean data use karo - missing values handle karo
2. **Feature Selection**: Important features choose karo
3. **Scaling**: Data ko same scale pe laao (normalization)
4. **Cross-Validation**: Multiple train-test splits use karo
5. **Regularization**: Overfitting prevent karne ke liye

## Summary

Is chapter mein humne:
- Machine Learning ke basics samjhe
- Supervised learning ka concept dekha
- Linear regression ka practical example kiya
- Model evaluation aur common problems dekhe

Next chapter mein hum Neural Networks ke bare mein padhenge - jo brain jaise systems hain!

### Exercise
1. Upar diye code ko modify karo aur different areas ke liye prices predict karo
2. Apne college marks aur study hours ka data collect karo aur regression try karo
3. K-means clustering ka research karo aur unsupervised learning ka example dekho