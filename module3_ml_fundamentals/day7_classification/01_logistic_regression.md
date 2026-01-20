# Logistic Regression

Logistic Regression adalah algoritma classification yang memprediksi probability suatu data point belonging ke suatu class.

---

## 1. Konsep Logistic Regression

Tidak seperti Linear Regression yang memprediksi continuous values, Logistic Regression memprediksi probability (0-1).

### Key Differences:

| Aspect | Linear Regression | Logistic Regression |
|--------|------------------|---------------------|
| Output | Continuous value | Probability (0-1) |
| Range | -∞ to ∞ | 0 to 1 |
| Use Case | Regression | Classification |
| Equation | y = β₀ + β₁x | p = 1 / (1 + e^(-z)) |

---

## 2. Sigmoid Function

Sigmoid function mengubah linear output ke probability 0-1.

### Formula:

```
σ(z) = 1 / (1 + e^(-z))

Dimana:
- σ: Sigmoid function
- z: Linear combination (β₀ + β₁x₁ + ... + βₙxₙ)
- e: Euler's number (~2.71828)
```

### Visualisasi:

```python
import numpy as np
import matplotlib.pyplot as plt

z = np.linspace(-10, 10, 100)
sigmoid = 1 / (1 + np.exp(-z))

plt.figure(figsize=(10, 5))
plt.plot(z, sigmoid, linewidth=3, color='blue')
plt.axhline(y=0.5, color='red', linestyle='--', label='Threshold 0.5')
plt.axvline(x=0, color='green', linestyle='--')
plt.xlabel('z (Linear Output)')
plt.ylabel('Probability')
plt.title('Sigmoid Function')
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()

# Properties:
# - z = 0 → σ(z) = 0.5
# - z → ∞ → σ(z) → 1
# - z → -∞ → σ(z) → 0
```

---

## 3. Binary Classification

Predict salah satu dari dua classes (0 atau 1).

### Example: Customer Churn Prediction

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Sample data: [age, tenure, monthly_bill] -> churn
X = np.array([
    [25, 12, 50],   # Young customer, low churn risk
    [30, 24, 75],
    [35, 36, 100],
    [40, 48, 125],  # Older, high churn risk
    [28, 6, 40],
    [32, 18, 80],
    [38, 30, 110],
    [42, 42, 130]
])

y = np.array([0, 0, 1, 1, 0, 1, 1, 1])  # 0: Stay, 1: Churn

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

# Train model
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)

print("Predictions:", y_pred)
print("Probabilities:")
print(y_pred_proba)

# Evaluate
accuracy = accuracy_score(y_test, y_pred)
print(f"\nAccuracy: {accuracy:.2f}")

# Feature coefficients
print("\nFeature Coefficients:")
features = ['Age', 'Tenure', 'Monthly Bill']
for feature, coef in zip(features, model.coef_[0]):
    print(f"{feature}: {coef:.4f}")

print(f"Intercept: {model.intercept_[0]:.4f}")
```

### Prediction Process:

```python
# 1. Calculate linear combination (z)
z = model.intercept_ + sum(model.coef_[0] * X_test[0])

# 2. Apply sigmoid function
probability = 1 / (1 + np.exp(-z))

# 3. Apply threshold (default 0.5)
prediction = 1 if probability >= 0.5 else 0

print(f"z = {z:.4f}")
print(f"Probability = {probability:.4f}")
print(f"Prediction = {prediction}")
```

---

## 4. Evaluation Metrics untuk Classification

### 1. Accuracy

Persentase predictions yang benar.

```python
from sklearn.metrics import accuracy_score

accuracy = accuracy_score(y_test, y_pred)
```

### 2. Confusion Matrix

```
                Predicted
               0     1
Actual  0     TN    FP
        1     FN    TP
```

- **TP (True Positive)**: Predicted 1, Actual 1 ✅
- **TN (True Negative)**: Predicted 0, Actual 0 ✅
- **FP (False Positive)**: Predicted 1, Actual 0 ❌
- **FN (False Negative)**: Predicted 0, Actual 1 ❌

```python
from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:")
print(cm)
```

### 3. Precision

Dari semua yang diprediksi 1, berapa yang benar?

```
Precision = TP / (TP + FP)
```

```python
from sklearn.metrics import precision_score

precision = precision_score(y_test, y_pred)
```

### 4. Recall

Dari semua yang actual 1, berapa yang terdeteksi?

```
Recall = TP / (TP + FN)
```

```python
from sklearn.metrics import recall_score

recall = recall_score(y_test, y_pred)
```

### 5. F1-Score

Harmonic mean dari precision dan recall.

```
F1 = 2 * (Precision * Recall) / (Precision + Recall)
```

```python
from sklearn.metrics import f1_score

f1 = f1_score(y_test, y_pred)
```

### 6. ROC-AUC

Area under ROC curve.

```python
from sklearn.metrics import roc_auc_score

y_pred_proba = model.predict_proba(X_test)[:, 1]
auc = roc_auc_score(y_test, y_pred_proba)
```

### Complete Classification Report:

```python
from sklearn.metrics import classification_report

report = classification_report(y_test, y_pred)
print("Classification Report:")
print(report)
```

Output:
```
              precision    recall  f1-score   support

           0       1.00      1.00      1.00         1
           1       1.00      1.00      1.00         1

    accuracy                           1.00         2
   macro avg       1.00      1.00      1.00         2
weighted avg       1.00      1.00      1.00         2
```

---

## 5. Complete Example: Breast Cancer Classification

```python
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler

# Load dataset
data = load_breast_cancer()
X = data.data
y = data.target

print("Dataset Info:")
print(f"Features: {X.shape[1]}")
print(f"Samples: {X.shape[0]}")
print(f"Classes: {data.target_names}")
print(f"Class distribution: {np.bincount(y)}")

# Scale features (penting untuk Logistic Regression!)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression(random_state=42, max_iter=1000)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)

# Evaluate
print("\n=== Model Performance ===")
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=data.target_names))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Feature importance
feature_importance = pd.DataFrame({
    'Feature': data.feature_names,
    'Coefficient': model.coef_[0]
}).sort_values('Coefficient', ascending=False)

print("\n=== Top 10 Most Important Features ===")
print(feature_importance.head(10))

# Predict for new sample
new_sample = X_test[[0]]
prediction = model.predict(new_sample)[0]
probability = model.predict_proba(new_sample)[0]

print(f"\n=== Single Prediction ===")
print(f"Actual: {data.target_names[y_test[0]]}")
print(f"Predicted: {data.target_names[prediction]}")
print(f"Probabilities: {dict(zip(data.target_names, probability))}")
```

---

## 6. Multi-class Classification

Logistic Regression juga bisa untuk multi-class (lebih dari 2 classes).

### Example: Iris Dataset

```python
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# Load dataset
data = load_iris()
X = data.data
y = data.target

print("Classes:", data.target_names)
print("Class distribution:", np.bincount(y))

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train (auto handles multi-class)
model = LogisticRegression(random_state=42, max_iter=200)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)

# Evaluate
accuracy = accuracy_score(y_test, y_pred)
print(f"\nAccuracy: {accuracy:.4f}")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=data.target_names))

# Single prediction
print("\n=== Single Prediction ===")
sample_idx = 0
print(f"Actual: {data.target_names[y_test[sample_idx]]}")
print(f"Predicted: {data.target_names[y_pred[sample_idx]]}")
print("Probabilities:")
for name, prob in zip(data.target_names, y_pred_proba[sample_idx]):
    print(f"  {name}: {prob:.4f}")
```

---

## 7. Advantages & Disadvantages

### Advantages:
✅ Simple dan mudah diinterpretasi
✅ Probabilistic output (tahu confidence)
✅ Works well untuk binary classification
✅ Training cepat
✅ Coefficients menunjukkan feature importance

### Disadvantages:
❌ Asumsi linear relationship
❌ Sensitif terhadap outliers
❌ Feature scaling diperlukan
❌ Performance kurang bagus untuk complex problems

---

## Latihan

### Latihan 1: Binary Classification
1. Buat dataset synthetic dengan 2 features
2. Train Logistic Regression
3. Hitung accuracy, precision, recall, F1
4. Visualisasi decision boundary

### Latihan 2: Real-world Classification
1. Gunakan Breast Cancer dataset
2. Train Logistic Regression dengan dan tanpa scaling
3. Bandingkan performance
4. Identifikasi features paling penting

### Latihan 3: Threshold Tuning
1. Train Logistic Regression
2. Prediksi dengan threshold berbeda (0.3, 0.5, 0.7)
3. Bandingkan precision dan recall untuk setiap threshold
4. Pilih threshold yang optimal untuk use case tertentu

---

## Summary

| Concept | Description |
|---------|-------------|
| **Sigmoid Function** | Transform linear output to probability (0-1) |
| **Binary Classification** | Predict one of two classes |
| **Multi-class** | Predict one of multiple classes |
| **Accuracy** | Percentage correct predictions |
| **Precision** | Of predicted 1s, how many are actually 1 |
| **Recall** | Of actual 1s, how many were detected |
| **F1-Score** | Harmonic mean of precision and recall |
| **ROC-AUC** | Area under ROC curve |
| **Confusion Matrix** | TP, TN, FP, FN breakdown |

Next: Decision Tree Classification → `02_decision_tree_classification.md`
