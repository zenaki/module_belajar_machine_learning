# Dataset Concepts untuk Machine Learning

## 1. Apa itu Dataset?

Dataset adalah kumpulan data yang digunakan untuk melatih dan mengevaluasi machine learning models.

---

## 2. Struktur Dataset

### Tabular Data Format (paling umum)

```
| age | income | education | city | purchased |
|-----|--------|-----------|------|-----------|
| 25  | 5000000| S1        | JKT  | 1         |
| 30  | 8000000| S2        | BDG  | 0         |
| 35  | 6000000| S1        | JKT  | 1         |
```

Dalam Python/Pandas:

```python
import pandas as pd

data = {
    'age': [25, 30, 35],
    'income': [5000000, 8000000, 6000000],
    'education': ['S1', 'S2', 'S1'],
    'city': ['JKT', 'BDG', 'JKT'],
    'purchased': [1, 0, 1]
}

df = pd.DataFrame(data)
print(df)
```

---

## 3. Types of Data

### A. Numerical Data

Data berupa angka yang bisa dihitung.

#### Continuous (Continuous)
```python
# Bisa berapa saja dalam range
height = 175.5        # cm
weight = 65.3         # kg
temperature = 36.5    # Celcius
salary = 5250000.50   # Rupiah
```

#### Discrete
```python
# Integer terhitung
age = 25             # tahun
number_of_rooms = 3  # kamar
children = 2         # anak
```

### B. Categorical Data

Data yang merepresentasikan kategori/group.

#### Nominal (No Order)
```python
color = ["red", "blue", "green", "yellow"]
city = ["Jakarta", "Bandung", "Surabaya"]
gender = ["male", "female", "other"]
```

#### Ordinal (Has Order)
```python
education_level = ["SD", "SMP", "SMA", "S1", "S2"]
satisfaction = ["sangat_buruk", "buruk", "biasa", "baik", "sangat_baik"]
income_class = ["low", "medium", "high"]
```

### C. Text Data

```python
review = "Produk ini sangat bagus, saya suka sekali!"
email = "Halo, ini adalah konfirmasi order Anda"
tweet = "Baru saja membeli laptop baru, semangat!"
```

### D. Time/Date Data

```python
date = "2024-01-15"
time = "14:30:00"
datetime = "2024-01-15 14:30:00"
timestamp = 1705319400  # Unix timestamp
```

---

## 4. Features dan Target

### Features (Input Variables)

Kolom yang digunakan untuk membuat prediction.

```python
features = {
    'age': 25,           # Feature 1
    'income': 5000000,   # Feature 2
    'education': 'S1',   # Feature 3
    'city': 'JKT'        # Feature 4
}
```

### Target (Output Variable)

Kolom yang ingin diprediksi.

```python
# Classification target
purchased = 1  # 0 atau 1 (biner)

# Regression target
price = 15000000  # numeric value

# Multi-class target
category = 'electronics'  # one of many classes
```

### X dan y Notation (Umum di ML)

```python
# X = Features matrix
X = df[['age', 'income', 'education', 'city']]

# y = Target vector
y = df['purchased']
```

---

## 5. Dataset untuk Different Tasks

### A. Regression (Predict Continuous Value)

Contoh: Predict House Price

```python
data = {
    'size': [100, 150, 200],        # sq meters
    'rooms': [2, 3, 4],             # number of rooms
    'age': [5, 10, 15],             # years old
    'location': ['center', 'center', 'suburb'],
    'price': [1000000000, 1500000000, 800000000]  # TARGET
}
```

**Target Type**: Continuous numerical

### B. Binary Classification (Predict 0/1)

Contoh: Customer Churn Prediction

```python
data = {
    'age': [25, 30, 35],
    'tenure': [12, 24, 36],
    'monthly_bill': [500000, 750000, 600000],
    'support_calls': [1, 3, 2],
    'churn': [0, 1, 0]  # TARGET: 0=stay, 1=leave
}
```

**Target Type**: Binary (0 or 1)

### C. Multi-class Classification

Contoh: Product Category Prediction

```python
data = {
    'title': ['Laptop Gaming', 'Kemeja Pria', 'Sepatu Lari'],
    'price': [15000000, 200000, 500000],
    'description': ['...', '...', '...'],
    'category': ['electronics', 'clothing', 'sports']  # TARGET
}
```

**Target Type**: Categorical (multiple classes)

---

## 6. Dataset Splits

### Train-Test Split

```python
# Biasanya 70-30, 80-20, atau 60-20-20
train_size = 0.7   # 70% untuk training
test_size = 0.3    # 30% untuk testing
```

**Purpose**:
- **Train set**: Melatih model (70-80%)
- **Test set**: Mengevaluasi model (20-30%)

### Train-Validation-Test Split

```python
train_size = 0.6    # 60% untuk training
val_size = 0.2      # 20% untuk validation
test_size = 0.2     # 20% untuk testing
```

**Purpose**:
- **Train set**: Melatih model (60%)
- **Validation set**: Tuning hyperparameters (20%)
- **Test set**: Final evaluation (20%)

---

## 7. Missing Values

### Types of Missing Values

```python
data = {
    'age': [25, 30, None, 35],        # None/NaN
    'income': [5000000, None, 6000000, 8000000],
    'education': ['S1', 'S2', None, 'S1']
}
```

### Common Causes:
- Data collection error
- User tidak mengisi field
- Sensor failure
- Data loss

### How to Handle:
- **Delete**: Hapus baris dengan missing values
- **Imputation**: Isi dengan nilai (mean, median, mode)
- **Advanced**: KNN imputation, MICE, dll

---

## 8. Outliers

### Apa itu Outliers?

Data point yang jauh berbeda dari data lainnya.

```python
# Contoh: Gaji karyawan
salaries = [5000000, 6000000, 7000000, 8000000, 100000000]
#                                                ^^^^^^^^
#                                                Outlier!
```

### Types:
- **Point outliers**: Single point yang jauh
- **Contextual outliers**: Context-dependent (e.g., high sales in holiday)
- **Collective outliers**: Group of points yang abnormal

### Detection Methods:
- Visual: Box plot, scatter plot
- Statistical: Z-score, IQR method
- ML: Isolation Forest, Local Outlier Factor

---

## 9. Data Quality Checklist

✅ **Data Completeness**: Tidak ada missing values (atau sudah dihandle)
✅ **Data Consistency**: Format data konsisten
✅ **Data Accuracy**: Values yang benar dan reasonable
✅ **Data Uniqueness**: No duplicate rows
✅ **Data Validity**: Values dalam range yang valid
✅ **Data Relevance**: Features relevan dengan problem

---

## 10. Common Dataset Sources

### Built-in Datasets (Scikit-learn)

```python
from sklearn.datasets import load_iris, load_breast_cancer, load_boston

# Iris dataset (classification)
iris = load_iris()

# Breast cancer (classification)
cancer = load_breast_cancer()

# Boston housing (regression)
boston = load_boston()
```

### Online Sources:
- **Kaggle**: kaggle.com/datasets
- **UCI Machine Learning Repository**: archive.ics.uci.edu
- **Google Dataset Search**: datasetsearch.research.google.com

### Real-world Sources:
- Database (SQL, MongoDB)
- CSV/Excel files
- JSON files
- API responses
- Web scraping

---

## 11. Example: Loading Dataset

```python
import pandas as pd

# Dari CSV
df = pd.read_csv('dataset.csv')

# Dari Excel
df = pd.read_excel('dataset.xlsx')

# Dari URL
url = 'https://raw.githubusercontent.com/dataset/source/data.csv'
df = pd.read_csv(url)

# Dari scikit-learn
from sklearn.datasets import load_iris
iris = load_iris()
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df['target'] = iris.target
```

---

## Latihan Pemahaman

### Quiz:
1. Apa perbedaan antara features dan target?
2. Bagaimana membedakan nominal dan ordinal categorical data?
3. Kenapa kita perlu split dataset menjadi train dan test?
4. Apa yang terjadi jika kita train dan test pada data yang sama?

### Mini Task:
1. Identifikasikan types of data dalam dataset ini:
   - Age (25)
   - Income (5000000)
   - Education Level (S1)
   - City (Jakarta)
   - Purchased (0/1)
2. Manakah yang merupakan features dan mana target?
3. Berikan contoh missing values dan outliers

---

## Summary

| Concept | Description | Example |
|---------|-------------|---------|
| **Features** | Input variables untuk prediction | age, income, education |
| **Target** | Output variable yang diprediksi | purchased, price |
| **Numerical** | Data angka | 25, 5000000 |
| **Categorical** | Data kategori | "Jakarta", "S1" |
| **Train Set** | Data untuk training model | 70-80% |
| **Test Set** | Data untuk evaluasi model | 20-30% |
| **Missing Values** | Data yang tidak ada/kosong | None, NaN |
| **Outliers** | Data yang abnormal/jauh | Salary 100 juta di antara 5-10 juta |

Next: Exploratory Data Analysis → `02_exploratory_data_analysis.md`
