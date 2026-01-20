# Pandas: Data Manipulation

Pandas adalah library Python paling populer untuk data manipulation dan analysis.

---

## 1. Apa itu Pandas?

Pandas menyediakan dua data structures utama:
- **Series**: 1D labeled array
- **DataFrame**: 2D labeled data structure (seperti Excel/SQL table)

---

## 2. Instalasi & Import

```bash
pip install pandas
```

```python
import pandas as pd
import numpy as np

print(f"Pandas version: {pd.__version__}")
```

---

## 3. Creating DataFrames

### From Dictionary

```python
data = {
    'nama': ['Dendi', 'Budi', 'Cici'],
    'umur': [25, 30, 28],
    'kota': ['Jakarta', 'Bandung', 'Surabaya']
}

df = pd.DataFrame(data)
print(df)
```

### From List

```python
# From list of lists
data = [
    ['Dendi', 25, 'Jakarta'],
    ['Budi', 30, 'Bandung'],
    ['Cici', 28, 'Surabaya']
]

df = pd.DataFrame(data, columns=['nama', 'umur', 'kota'])
print(df)
```

### From NumPy Array

```python
import numpy as np

arr = np.random.rand(5, 3)
df = pd.DataFrame(arr, columns=['A', 'B', 'C'])
print(df)
```

### From CSV/Excel

```python
# CSV
df = pd.read_csv('data.csv')

# Excel
df = pd.read_excel('data.xlsx')
```

---

## 4. Exploring Data

### Basic Info

```python
df = pd.DataFrame({
    'age': [25, 30, 35, 40],
    'income': [5000000, 8000000, 6000000, 9000000],
    'city': ['JKT', 'BDG', 'JKT', 'SBY']
})

print(df.head(3))      # 3 baris pertama
print(df.tail(2))      # 2 baris terakhir
print(df.shape)        # (4, 3) - rows, columns
print(df.columns)      # Column names
print(df.index)        # Index labels
print(df.dtypes)       # Data types
print(df.info())       # Detailed info
print(df.describe())   # Statistik dasar untuk numeric columns
```

### Basic Statistics

```python
print(df['age'].mean())      # Mean
print(df['age'].median())    # Median
print(df['age'].mode())      # Mode
print(df['age'].std())       # Standard deviation
print(df['age'].var())       # Variance
print(df['age'].min())       # Minimum
print(df['age'].max())       # Maximum
print(df['age'].sum())       # Sum
print(df['age'].count())     # Count non-null
```

---

## 5. Selection & Filtering

### Select Columns

```python
# Single column (returns Series)
print(df['age'])

# Single column (returns DataFrame)
print(df[['age']])

# Multiple columns
print(df[['age', 'income']])
```

### Select Rows by Label

```python
# Set custom index
df_indexed = df.set_index('city')

# Select by label
print(df_indexed.loc['JKT'])
print(df_indexed.loc[['JKT', 'BDG']])
print(df_indexed.loc['JKT', 'age'])
```

### Select Rows by Position

```python
# Select by integer position
print(df.iloc[0])           # Baris pertama
print(df.iloc[0:3])         # Baris 0-2
print(df.iloc[0, 1])        # Baris 0, kolom 1
```

### Conditional Filtering

```python
# Single condition
print(df[df['age'] > 30])

# Multiple conditions (AND)
print(df[(df['age'] > 25) & (df['city'] == 'JKT')])

# Multiple conditions (OR)
print(df[(df['city'] == 'JKT') | (df['city'] == 'BDG')])

# Using .isin()
print(df[df['city'].isin(['JKT', 'BDG'])])
```

---

## 6. Adding/Modifying Data

### Add New Column

```python
# From existing columns
df['age_plus_5'] = df['age'] + 5

# Constant value
df['country'] = 'Indonesia'

# Conditional
df['is_adult'] = df['age'] >= 18

# From function
df['income_million'] = df['income'] / 1000000

print(df)
```

### Modify Column

```python
# Update column
df['age'] = df['age'] + 1

# Update specific rows
df.loc[df['city'] == 'JKT', 'city'] = 'Jakarta'

print(df)
```

---

## 7. Deleting Data

### Drop Columns

```python
# Drop single column
df_dropped = df.drop('country', axis=1)

# Drop multiple columns
df_dropped = df.drop(['country', 'is_adult'], axis=1)

# Inplace (modify original DataFrame)
df.drop('country', axis=1, inplace=True)
```

### Drop Rows

```python
# Drop by index
df_dropped = df.drop(0)  # Drop row dengan index 0

# Drop by condition
df_filtered = df[df['age'] > 30]
```

---

## 8. Sorting

```python
# Sort by single column
df_sorted = df.sort_values('age')

# Sort by multiple columns
df_sorted = df.sort_values(['city', 'age'])

# Sort descending
df_sorted = df.sort_values('age', ascending=False)

print(df_sorted)
```

---

## 9. GroupBy Operations

```python
# Sample data
data = {
    'city': ['JKT', 'JKT', 'BDG', 'BDG', 'JKT'],
    'age': [25, 30, 28, 35, 40],
    'income': [5000000, 8000000, 6000000, 9000000, 7000000]
}

df = pd.DataFrame(data)

# Group by city
grouped = df.groupby('city')

# Mean per group
print(grouped.mean())

# Sum per group
print(grouped.sum())

# Count per group
print(grouped.count())

# Multiple aggregations
print(grouped.agg({
    'age': ['mean', 'std'],
    'income': ['sum', 'mean']
}))
```

---

## 10. Handling Missing Values

### Detect Missing Values

```python
# Create DataFrame with missing values
df = pd.DataFrame({
    'age': [25, 30, None, 35],
    'income': [5000000, None, 6000000, 8000000],
    'city': ['JKT', 'BDG', None, 'SBY']
})

print(df)
print("\nMissing values:")
print(df.isnull())
print("\nCount missing values:")
print(df.isnull().sum())
```

### Drop Missing Values

```python
# Drop rows with ANY missing values
df_dropped = df.dropna()

# Drop rows with ALL missing values
df_dropped = df.dropna(how='all')

# Drop columns with missing values
df_dropped = df.dropna(axis=1)

# Threshold (keep rows with at least N non-null values)
df_dropped = df.dropna(thresh=2)
```

### Fill Missing Values

```python
# Fill with constant value
df_filled = df.fillna(0)

# Fill with mean
df['age'] = df['age'].fillna(df['age'].mean())

# Fill with median
df['income'] = df['income'].fillna(df['income'].median())

# Fill with mode (categorical)
df['city'] = df['city'].fillna(df['city'].mode()[0])

# Forward fill (use previous value)
df_filled = df.fillna(method='ffill')

# Backward fill (use next value)
df_filled = df.fillna(method='bfill')

print(df_filled)
```

---

## 11. Data Type Conversion

```python
df = pd.DataFrame({
    'age': ['25', '30', '35'],
    'income': ['5000000', '8000000', '6000000'],
    'is_active': ['True', 'False', 'True']
})

print(df.dtypes)

# Convert to numeric
df['age'] = pd.to_numeric(df['age'])
df['income'] = pd.to_numeric(df['income'])

# Convert to boolean
df['is_active'] = df['is_active'].map({'True': True, 'False': False})

# Convert to category (memory efficient)
df['city'] = df['city'].astype('category')

print(df.dtypes)
```

---

## 12. Concatenating & Merging

### Concat

```python
df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df2 = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})

# Concat vertically (add rows)
result = pd.concat([df1, df2], ignore_index=True)

# Concat horizontally (add columns)
result = pd.concat([df1, df2], axis=1)

print(result)
```

### Merge

```python
# Left table
df1 = pd.DataFrame({
    'id': [1, 2, 3],
    'name': ['A', 'B', 'C']
})

# Right table
df2 = pd.DataFrame({
    'id': [1, 2, 4],
    'value': [10, 20, 40]
})

# Inner join (default)
result = pd.merge(df1, df2, on='id')

# Left join
result = pd.merge(df1, df2, on='id', how='left')

# Right join
result = pd.merge(df1, df2, on='id', how='right')

# Outer join
result = pd.merge(df1, df2, on='id', how='outer')

print(result)
```

---

## 13. Saving Data

```python
# Save to CSV
df.to_csv('output.csv', index=False)

# Save to Excel
df.to_excel('output.xlsx', index=False)

# Save to JSON
df.to_json('output.json')
```

---

## 14. Practical ML Examples

### Example 1: Feature Extraction

```python
df = pd.DataFrame({
    'full_name': ['Dendi Gema', 'Budi Santoso', 'Cici Pratama'],
    'birth_year': [1990, 1985, 1992]
})

# Extract first name
df['first_name'] = df['full_name'].str.split().str[0]

# Calculate age from birth year
current_year = 2024
df['age'] = current_year - df['birth_year']

# Age group
df['age_group'] = pd.cut(
    df['age'],
    bins=[0, 25, 35, 100],
    labels=['young', 'middle', 'senior']
)

print(df)
```

### Example 2: Data Cleaning Pipeline

```python
# Load data with issues
data = {
    'age': [25, 30, -5, 35, 200],  # Invalid ages
    'income': [5000000, None, 6000000, 8000000, None],  # Missing
    'gender': ['male', 'female', 'male', None, 'male']  # Missing
}

df = pd.DataFrame(data)

print("Original:")
print(df)

# 1. Handle invalid ages
df.loc[df['age'] < 0, 'age'] = None
df.loc[df['age'] > 120, 'age'] = None

# 2. Fill missing values
df['age'] = df['age'].fillna(df['age'].median())
df['income'] = df['income'].fillna(df['income'].mean())
df['gender'] = df['gender'].fillna(df['gender'].mode()[0])

# 3. Ensure correct types
df['age'] = df['age'].astype(int)
df['income'] = df['income'].astype(int)

print("\nCleaned:")
print(df)
```

### Example 3: Train-Test Split

```python
# Sample data
df = pd.DataFrame({
    'feature1': np.random.rand(100),
    'feature2': np.random.rand(100),
    'target': np.random.randint(0, 2, 100)
})

# Shuffle data
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Split 80-20
train_size = int(0.8 * len(df))
train = df.iloc[:train_size]
test = df.iloc[train_size:]

print(f"Train size: {len(train)}")
print(f"Test size: {len(test)}")

# Save
train.to_csv('train.csv', index=False)
test.to_csv('test.csv', index=False)
```

---

## Latihan

### Latihan 1: Data Exploration
1. Buat DataFrame dengan data: nama, umur, gaji, kota (10 baris)
2. Tampilkan statistik dasar
3. Hitung rata-rata gaji per kota
4. Filter data untuk umur > 25

### Latihan 2: Data Cleaning
1. Tambahkan missing values ke dataset
2. Handle missing values dengan mean/median/mode
3. Remove outliers
4. Validasi data types

### Latihan 3: Feature Engineering
1. Buat features baru dari existing columns
2. Create age groups
3. Create income categories
4. Create flags (is_adult, is_high_income)

---

## Summary

| Operation | Method | Example |
|-----------|--------|---------|
| Read CSV | `pd.read_csv()` | `pd.read_csv('file.csv')` |
| Write CSV | `df.to_csv()` | `df.to_csv('output.csv')` |
| Select column | `df['col']` | `df['age']` |
| Filter | `df[condition]` | `df[df['age'] > 25]` |
| Group | `df.groupby()` | `df.groupby('city').mean()` |
| Sort | `df.sort_values()` | `df.sort_values('age')` |
| Fill NA | `df.fillna()` | `df.fillna(0)` |
| Drop NA | `df.dropna()` | `df.dropna()` |
| Merge | `pd.merge()` | `pd.merge(df1, df2)` |

Next: Matplotlib → `03_matplotlib.md`
