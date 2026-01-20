# Linear Regression

Linear Regression adalah algoritma ML paling dasar untuk prediction tasks.

---

## 1. Konsep Linear Regression

Linear Regression memodelkan hubungan linear antara input features (X) dan target (y).

### Equation:

```
y = β₀ + β₁x₁ + β₂x₂ + ... + βₙxₙ + ε

Dimana:
- y: Target variable
- β₀: Intercept
- β₁...βₙ: Coefficients untuk setiap feature
- x₁...xₙ: Input features
- ε: Error term
```

### Visualisasi:

Untuk single feature:
```
y = β₀ + β₁x

Target (y)
  ↑
  │    ●      ●
  │       ●
  │          ●
  │      ●
  │ ●        ●
  │   ●          ●
  └─────────────→ Feature (x)
```

---

## 2. Simple Linear Regression

Satu feature, satu target.

### Example: Predict Income dari Age

```python
import numpy as np
from sklearn.linear_model import LinearRegression

# Data
X = np.array([25, 30, 35, 40, 45]).reshape(-1, 1)  # Age
y = np.array([5000000, 7000000, 9000000, 11000000, 13000000])  # Income

# Create dan train model
model = LinearRegression()
model.fit(X, y)

# Predict
age = 32
predicted_income = model.predict([[age]])
print(f"Predicted income for age {age}: Rp {predicted_income[0]:,.0f}")

# Model parameters
print(f"Intercept: {model.intercept_:,.0f}")
print(f"Coefficient: {model.coef_[0]:,.0f}")

# Equation: Income = -2000000 + 300000 * Age
```

### Visualisasi:

```python
import matplotlib.pyplot as plt

# Plot data
plt.scatter(X, y, color='blue', label='Actual')

# Plot regression line
X_range = np.linspace(25, 45, 100).reshape(-1, 1)
y_pred = model.predict(X_range)
plt.plot(X_range, y_pred, color='red', label='Regression Line')

plt.xlabel('Age')
plt.ylabel('Income')
plt.title('Income vs Age')
plt.legend()
plt.show()
```

---

## 3. Multiple Linear Regression

Multiple features, satu target.

### Example: Predict House Price

```python
from sklearn.linear_model import LinearRegression
import pandas as pd

# Data: [size, rooms, age] -> price
X = np.array([
    [100, 2, 5],   # 100m², 2 rooms, 5 years old
    [150, 3, 10],
    [200, 4, 15],
    [120, 2, 3],
    [180, 3, 8]
])

y = np.array([1000000000, 1500000000, 2000000000, 1200000000, 1800000000])  # Price

# Create model
model = LinearRegression()
model.fit(X, y)

# Predict new house
new_house = [[170, 3, 7]]
predicted_price = model.predict(new_house)

print(f"Predicted price: Rp {predicted_price[0]:,.0f}")

# Feature importance
print("\nFeature Coefficients:")
features = ['Size (m²)', 'Rooms', 'Age']
for feature, coef in zip(features, model.coef_):
    print(f"{feature}: {coef:,.0f}")

print(f"Intercept: {model.intercept_:,.0f}")
```

---

## 4. Train-Test Split

Selalu split data sebelum training!

```python
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression
import numpy as np

# Generate sample data
np.random.seed(42)
X = np.random.rand(100, 2) * 100  # 100 samples, 2 features
y = 3 * X[:, 0] + 2 * X[:, 1] + 10 + np.random.randn(100) * 5

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
y_train_pred = model.predict(X_train)
y_test_pred = model.predict(X_test)

# Evaluate
train_mse = mean_squared_error(y_train, y_train_pred)
test_mse = mean_squared_error(y_test, y_test_pred)
train_r2 = r2_score(y_train, y_train_pred)
test_r2 = r2_score(y_test, y_test_pred)

print("Training Set:")
print(f"  MSE: {train_mse:.2f}")
print(f"  R²: {train_r2:.4f}")

print("\nTest Set:")
print(f"  MSE: {test_mse:.2f}")
print(f"  R²: {test_r2:.4f}")
```

---

## 5. Evaluation Metrics untuk Regression

### 1. Mean Squared Error (MSE)

Rata-rata kuadrat selisih antara predicted dan actual values.

```python
from sklearn.metrics import mean_squared_error

mse = mean_squared_error(y_test, y_pred)
```

### 2. Root Mean Squared Error (RMSE)

Akar dari MSE, satuan sama dengan target.

```python
import numpy as np

rmse = np.sqrt(mean_squared_error(y_test, y_pred))
```

### 3. Mean Absolute Error (MAE)

Rata-rata absolute selisih.

```python
from sklearn.metrics import mean_absolute_error

mae = mean_absolute_error(y_test, y_pred)
```

### 4. R² Score (Coefficient of Determination)

Persentase variance yang dijelaskan oleh model.

```python
from sklearn.metrics import r2_score

r2 = r2_score(y_test, y_pred)

# R² ranges from -∞ to 1
# 1 = Perfect fit
# 0 = Model sama seperti mean
# < 0 = Model lebih jelek dari mean
```

### Comparison:

| Metric | Range | Better | Use Case |
|--------|-------|--------|----------|
| MSE | 0 to ∞ | Lower | Penalizes large errors |
| RMSE | 0 to ∞ | Lower | Same unit as target |
| MAE | 0 to ∞ | Lower | Robust to outliers |
| R² | -∞ to 1 | Higher | Explained variance |

---

## 6. Complete Example: House Price Prediction

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from sklearn.datasets import fetch_california_housing

# Load dataset
data = fetch_california_housing()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = data.target

print("Dataset Info:")
print(f"Features: {X.shape[1]}")
print(f"Samples: {X.shape[0]}")
print(f"\nFeatures: {', '.join(data.feature_names)}")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
y_train_pred = model.predict(X_train)
y_test_pred = model.predict(X_test)

# Evaluate
metrics = {
    'Training MSE': mean_squared_error(y_train, y_train_pred),
    'Test MSE': mean_squared_error(y_test, y_test_pred),
    'Training MAE': mean_absolute_error(y_train, y_train_pred),
    'Test MAE': mean_absolute_error(y_test, y_test_pred),
    'Training R²': r2_score(y_train, y_train_pred),
    'Test R²': r2_score(y_test, y_test_pred),
}

print("\n=== Model Performance ===")
for metric, value in metrics.items():
    print(f"{metric}: {value:.4f}")

# Feature coefficients
print("\n=== Feature Importance ===")
coefficients = pd.DataFrame({
    'Feature': data.feature_names,
    'Coefficient': model.coef_
}).sort_values('Coefficient', ascending=False)

print(coefficients)

# Predict for new house
new_house = X_test.iloc[[0]]
predicted_price = model.predict(new_house)
actual_price = y_test.iloc[0]

print(f"\n=== Single Prediction ===")
print(f"Actual Price: {actual_price:.2f}")
print(f"Predicted Price: {predicted_price[0]:.2f}")
print(f"Error: {abs(actual_price - predicted_price[0]):.2f}")
```

---

## 7. Assumptions of Linear Regression

Linear Regression memiliki beberapa assumptions:

### 1. Linearity
Hubungan antara X dan y harus linear.

**Check**: Scatter plot antara X dan y

### 2. Independence
Observations harus independent satu sama lain.

**Check**: No autocorrelation dalam residuals

### 3. Homoscedasticity
Variance residuals harus konstan.

**Check**: Residual plot, variance harus sama di semua levels

### 4. Normality
Residuals harus terdistribusi normal.

**Check**: Q-Q plot, histogram

### 5. No Multicollinearity
Features tidak boleh highly correlated satu sama lain.

**Check**: Correlation matrix, VIF (Variance Inflation Factor)

---

## 8. Advantages & Disadvantages

### Advantages:
✅ Simple dan mudah diinterpretasi
✅ Training cepat
✅ Coefficients menunjukkan feature importance
✅ Baseline yang baik untuk regression problems

### Disadvantages:
❌ Asumsi harus terpenuhi
❌ Sensitif terhadap outliers
❌ Hanya capture linear relationships
❌ Performance kurang bagus untuk complex relationships

---

## Latihan

### Latihan 1: Simple Linear Regression
1. Buat data age vs income (minimal 20 samples)
2. Train simple linear regression model
3. Visualisasi scatter plot dan regression line
4. Predict income untuk umur 28

### Latihan 2: Multiple Linear Regression
1. Gunakan California Housing dataset
2. Train multiple linear regression
3. Hitung semua metrics (MSE, RMSE, MAE, R²)
4. Identifikasi 5 features paling penting

### Latihan 3: Model Comparison
1. Train Linear Regression pada 2 datasets berbeda
2. Bandingkan performance
3. Jelaskan perbedaannya

---

## Summary

| Concept | Description |
|---------|-------------|
| **Linear Regression** | Model linear relationship antara X dan y |
| **Simple LR** | Satu feature |
| **Multiple LR** | Multiple features |
| **MSE** | Mean Squared Error |
| **RMSE** | Root MSE, same unit as target |
| **MAE** | Mean Absolute Error |
| **R²** | Coefficient of Determination |
| **Intercept** | Nilai y ketika semua X = 0 |
| **Coefficients** | Effect setiap feature ke y |

Next: Decision Tree Regression → `02_decision_tree_regression.md`
