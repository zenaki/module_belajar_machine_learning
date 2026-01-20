# Introduction to Machine Learning

## 1. Apa itu Machine Learning?

Machine Learning (ML) adalah subset dari Artificial Intelligence (AI) yang membuat computer bisa belajar dari data tanpa diprogram secara eksplisit.

### Traditional Programming vs Machine Learning

**Traditional Programming:**
```
Data + Rules = Output
```

**Machine Learning:**
```
Data + Output = Rules (Model)
```

---

## 2. Why Machine Learning?

### Problems yang Sulit Diatasi dengan Traditional Programming:

1. **Too Complex Rules**: Bisa memprediksi jika diberi data yang cukup
2. **Changing Patterns**: Model bisa adapt ke data baru
3. **Discover Patterns**: Bisa menemukan pola yang tidak terlihat oleh manusia

### Example: Email Spam Filter

**Traditional Approach:**
```python
def is_spam(email):
    if "viagra" in email.lower():
        return True
    if "win money" in email.lower():
        return True
    # ... ribuan rules lebih banyak!
```

**Machine Learning Approach:**
```python
# Train model dengan ribuan email (spam dan non-spam)
model.fit(X_train_emails, y_train_labels)

# Model belajar pola sendiri
is_spam = model.predict(new_email)
```

---

## 3. Types of Machine Learning

### A. Supervised Learning

Model belajar dari labeled data (data dengan jawaban benar).

**Key Characteristics:**
- Data memiliki features (X) dan target (y)
- Goal: Predict target untuk new data

**Types:**
- **Classification**: Predict class/category (e.g., spam/not spam)
- **Regression**: Predict numeric value (e.g., house price)

**Examples:**
```
Input: Foto hewan → Output: Kucing/Anak (Classification)
Input: Fitur rumah → Output: Harga rumah (Regression)
Input: Teks review → Output: Sentimen positif/negatif (Classification)
```

### B. Unsupervised Learning

Model belajar dari unlabeled data (tanpa jawaban benar).

**Key Characteristics:**
- Hanya ada features (X), tidak ada target (y)
- Goal: Discover patterns/groups dalam data

**Types:**
- **Clustering**: Group similar data points
- **Dimensionality Reduction**: Reduce number of features

**Examples:**
```
Input: Data pelanggan → Output: Group pelanggan berdasarkan behavior (Clustering)
Input: High-dimensional data → Output: 2D visualization (Dimensionality Reduction)
```

### C. Reinforcement Learning

Model belajar melalui trial and error dengan reward/penalty.

**Key Characteristics:**
- Agent mengambil actions dalam environment
- Mendapatkan reward/penalty untuk setiap action
- Goal: Maximize total reward

**Examples:**
```
Game: Agent belajar bermain game (Chess, Go)
Robotics: Robot belajar berjalan
Autonomous Driving: Mobil belajar mengemudi
```

---

## 4. ML Workflow

### Step 1: Problem Definition

Define apa yang ingin dicapai.

```
❌ Bad: "Saya ingin pakai machine learning"
✅ Good: "Saya ingin predict customer churn dengan accuracy 85%"
```

### Step 2: Data Collection

Kumpulkan data yang relevan.

**Sources:**
- Database
- API
- Web scraping
- Surveys
- Public datasets

### Step 3: Data Preprocessing

Clean dan prepare data.

```
Raw Data → Clean Data → Feature Engineering → Ready for ML
```

**Tasks:**
- Handle missing values
- Encode categorical variables
- Scale/normalize features
- Split train-test sets

### Step 4: Model Training

Train model dengan training data.

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)
```

### Step 5: Model Evaluation

Evaluate model dengan test data.

```python
from sklearn.metrics import accuracy_score

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
```

### Step 6: Model Deployment

Deploy model ke production.

```
Model → API → User
```

---

## 5. Key ML Concepts

### A. Features (X)

Variables yang digunakan untuk prediction.

```python
features = {
    'age': 25,
    'income': 5000000,
    'education': 'S1'
}
```

### B. Target (y)

Variable yang ingin diprediksi.

```python
# Classification
target = "churn"  # 0 atau 1

# Regression
target = "price"  # numeric value
```

### C. Training vs Testing

**Training Set**: Data untuk belajar (70-80%)
**Testing Set**: Data untuk evaluasi (20-30%)

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
```

### D. Overfitting vs Underfitting

**Overfitting**: Model terlalu "hafal" training data, perform jelek di test data.

```
Training Accuracy: 99%
Test Accuracy: 60%  ← Overfitting!
```

**Underfitting**: Model terlalu sederhana, tidak capture patterns.

```
Training Accuracy: 60%
Test Accuracy: 65%  ← Underfitting!
```

**Good Fit**: Balance antara training dan test performance.

```
Training Accuracy: 85%
Test Accuracy: 83%  ← Good!
```

### E. Bias-Variance Tradeoff

```
High Bias + High Variance = Overfitting
Low Bias + High Variance = Overfitting
High Bias + Low Variance = Underfitting
Low Bias + Low Variance = Ideal
```

---

## 6. Popular ML Algorithms

### A. Linear Models
- Linear Regression
- Logistic Regression
- Ridge/Lasso Regression

### B. Tree-based Models
- Decision Trees
- Random Forest
- Gradient Boosting (XGBoost, LightGBM)

### C. Distance-based Models
- K-Nearest Neighbors (KNN)
- Support Vector Machines (SVM)

### D. Probabilistic Models
- Naive Bayes
- Gaussian Processes

### E. Neural Networks
- Feed Forward Neural Networks
- Convolutional Neural Networks (CNN)
- Recurrent Neural Networks (RNN)
- Transformers

---

## 7. ML for Different Tasks

### Regression (Predict Numbers)

**Use Cases:**
- House price prediction
- Sales forecasting
- Stock price prediction
- Demand prediction

**Popular Models:**
- Linear Regression
- Random Forest Regressor
- XGBoost Regressor
- Neural Networks

### Classification (Predict Categories)

**Use Cases:**
- Email spam detection
- Customer churn prediction
- Credit scoring
- Image classification
- Sentiment analysis

**Popular Models:**
- Logistic Regression
- Decision Trees
- Random Forest
- XGBoost Classifier
- Neural Networks

### Clustering (Group Similar Data)

**Use Cases:**
- Customer segmentation
- Document clustering
- Image segmentation
- Anomaly detection

**Popular Models:**
- K-Means
- Hierarchical Clustering
- DBSCAN
- Gaussian Mixture Models

---

## 8. ML Libraries in Python

### Scikit-learn (sklearn)
```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score
```

### TensorFlow / Keras
```python
import tensorflow as tf
from tensorflow import keras
```

### PyTorch
```python
import torch
import torch.nn as nn
```

### XGBoost / LightGBM / CatBoost
```python
import xgboost as xgb
import lightgbm as lgb
```

---

## 9. Example: Simple ML Workflow

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# 1. Load data
iris = load_iris()
X = iris.data
y = iris.target

# 2. Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# 3. Create model
model = LogisticRegression()

# 4. Train model
model.fit(X_train, y_train)

# 5. Predict
y_pred = model.predict(X_test)

# 6. Evaluate
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2f}")
```

---

## 10. ML vs Deep Learning

### Machine Learning
- Biasanya manual feature engineering
- Lebih interpretable
- Work well dengan small to medium datasets
- Faster training

### Deep Learning
- Automatic feature learning
- Black box (less interpretable)
- Need large datasets
- Computationally expensive

**When to use Deep Learning:**
- Image/video processing
- Natural language processing
- Large-scale problems
- Complex pattern recognition

---

## Latihan Pemahaman

### Quiz:
1. Apa perbedaan antara Supervised dan Unsupervised Learning?
2. Apa yang dimaksud dengan overfitting?
3. Kenapa kita perlu split dataset menjadi train dan test?
4. Apa perbedaan antara Regression dan Classification?

### Mini Task:
Identifikasi tipe ML untuk kasus berikut:
1. Predict harga rumah
2. Deteksi spam email
3. Group pelanggan berdasarkan behavior
4. Recognize image (kucing/anjing)

---

## Summary

| Concept | Description |
|---------|-------------|
| **Supervised Learning** | Learn from labeled data |
| **Unsupervised Learning** | Learn from unlabeled data |
| **Classification** | Predict categories |
| **Regression** | Predict numbers |
| **Overfitting** | Model hafal training data |
| **Underfitting** | Model terlalu sederhana |
| **Training Set** | Data untuk belajar |
| **Test Set** | Data untuk evaluasi |

Next: Supervised Learning → `02_supervised_learning.md`
