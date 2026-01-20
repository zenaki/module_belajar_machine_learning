# NumPy: Numerical Computing

NumPy (Numerical Python) adalah library fundamental untuk scientific computing di Python. Sangat penting untuk machine learning!

---

## Apa itu NumPy?

NumPy menyediakan:
- **Array object** yang powerful dan efficient
- **Fungsi matematika** tingkat tinggi
- **Tools untuk integrasi** dengan C/C++
- **Linear algebra**, Fourier transform, random number generation

---

## Instalasi NumPy

```bash
pip install numpy
```

---

## Import NumPy

```python
import numpy as np

print(f"NumPy version: {np.__version__}")
```

---

## 1. NumPy Array vs Python List

### Python List vs NumPy Array

```python
# Python List
python_list = [1, 2, 3, 4, 5]

# NumPy Array
numpy_array = np.array([1, 2, 3, 4, 5])

print("Python List:", python_list)
print("NumPy Array:", numpy_array)
print("Type python_list:", type(python_list))
print("Type numpy_array:", type(numpy_array))
```

### Perbedaan Utama:

```python
# 1. Homogeneous (satu tipe data)
arr = np.array([1, 2, 3, 4.5])  # Semua jadi float
print(arr)  # [1. 2. 3. 4.5]

# 2. Vectorized operations (lebih cepat!)
list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Python List (slow)
result_list = [x + y for x, y in zip(list1, list2)]
print("List addition:", result_list)

# NumPy (fast)
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
result_array = arr1 + arr2
print("NumPy addition:", result_array)
```

---

## 2. Creating Arrays

### Berbagai cara membuat array:

```python
# Dari list
arr1 = np.array([1, 2, 3, 4, 5])

# Dari range (seperti Python range)
arr2 = np.arange(0, 10, 2)  # start, stop, step
print(arr2)  # [0 2 4 6 8]

# Zeros
zeros = np.zeros((2, 3))  # 2 baris, 3 kolom
print("\nZeros:")
print(zeros)

# Ones
ones = np.ones((3, 2))
print("\nOnes:")
print(ones)

# Full dengan nilai tertentu
full = np.full((2, 2), 7)
print("\nFull:")
print(full)

# Identity matrix
identity = np.eye(3)
print("\nIdentity Matrix:")
print(identity)

# Random values
random = np.random.rand(2, 3)  # Random 0-1
print("\nRandom (0-1):")
print(random)

random_int = np.random.randint(0, 100, (2, 3))  # Random integer
print("\nRandom integers:")
print(random_int)

# Linspace (linearly spaced)
linspace = np.linspace(0, 10, 5)  # 5 nilai antara 0-10
print("\nLinspace:")
print(linspace)
```

---

## 3. Array Attributes

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

print("Array:")
print(arr)
print(f"Shape: {arr.shape}")  # (2, 3) - 2 baris, 3 kolom
print(f"Size: {arr.size}")    # 6 - total elements
print(f"Dimensions: {arr.ndim}")  # 2 - 2D
print(f"Dtype: {arr.dtype}")  # int64
print(f"Nbytes: {arr.nbytes}")  # 48 bytes
```

---

## 4. Array Indexing & Slicing

### 1D Array

```python
arr = np.array([10, 20, 30, 40, 50])

print("Original:", arr)
print("arr[0]:", arr[0])        # 10 - element pertama
print("arr[-1]:", arr[-1])      # 50 - element terakhir
print("arr[1:4]:", arr[1:4])    # [20 30 40] - slice
print("arr[:3]:", arr[:3])      # [10 20 30] - dari awal sampai index 2
print("arr[2:]:", arr[2:])      # [30 40 50] - dari index 2 sampai akhir
```

### 2D Array

```python
arr = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])

print("Original 2D array:")
print(arr)

# Single element
print("\narr[0, 0]:", arr[0, 0])  # 1
print("arr[1, 2]:", arr[1, 2])  # 7

# Slice baris
print("\narr[0]:", arr[0])  # [1 2 3 4] - baris pertama
print("arr[1:]:", arr[1:])  # [[5 6 7 8], [9 10 11 12]]

# Slice kolom
print("\narr[:, 0]:", arr[:, 0])  # [1 5 9] - kolom pertama
print("arr[:, 1:3]:", arr[:, 1:3])  # Kolom 1-2
print(arr[:, 1:3])
# [[2 3]
#  [6 7]
#  [10 11]]

# Subarray
print("\narr[0:2, 1:3]:")
print(arr[0:2, 1:3])
# [[2 3]
#  [6 7]]
```

### Fancy Indexing

```python
arr = np.array([10, 20, 30, 40, 50])

# Index dengan list
indices = [0, 2, 4]
print(arr[indices])  # [10 30 50]

# Boolean indexing
condition = arr > 30
print(condition)  # [False False False  True  True]
print(arr[condition])  # [40 50]

# More complex
print(arr[(arr > 15) & (arr < 45)])  # [20 30 40]
```

---

## 5. Array Operations

### Arithmetic Operations

```python
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([5, 6, 7, 8])

# Element-wise operations
print("Addition:", arr1 + arr2)       # [6 8 10 12]
print("Subtraction:", arr1 - arr2)    # [-4 -4 -4 -4]
print("Multiplication:", arr1 * arr2) # [5 12 21 32]
print("Division:", arr1 / arr2)       # [0.2 0.333 0.428 0.5]

# Scalar operations
print("\narr1 + 10:", arr1 + 10)     # [11 12 13 14]
print("arr1 * 2:", arr1 * 2)          # [2 4 6 8]

# Power
print("arr1 ** 2:", arr1 ** 2)        # [1 4 9 16]
print("np.sqrt(arr1):", np.sqrt(arr1))  # [1. 1.414 1.732 2.]
```

### Statistical Operations

```python
arr = np.array([1, 2, 3, 4, 5])

print("Mean:", np.mean(arr))        # 3.0
print("Median:", np.median(arr))     # 3.0
print("Std Dev:", np.std(arr))       # 1.414
print("Variance:", np.var(arr))      # 2.0
print("Min:", np.min(arr))           # 1
print("Max:", np.max(arr))           # 5
print("Sum:", np.sum(arr))           # 15
print("Product:", np.prod(arr))      # 120

# Axis operations (untuk 2D)
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print("\n2D Array:")
print(arr2d)

print("\nSum all:", np.sum(arr2d))              # 21
print("Sum per column (axis=0):", np.sum(arr2d, axis=0))  # [5 7 9]
print("Sum per row (axis=1):", np.sum(arr2d, axis=1))    # [6 15]
print("Mean per row:", np.mean(arr2d, axis=1))           # [2. 5.]
```

---

## 6. Reshaping & Transpose

```python
# Reshape
arr = np.arange(12)
print("Original:", arr)

reshaped = arr.reshape(3, 4)
print("\nReshaped to 3x4:")
print(reshaped)

reshaped2 = arr.reshape(4, 3)
print("\nReshaped to 4x3:")
print(reshaped2)

# Flatten
flattened = reshaped.flatten()
print("\nFlattened:", flattened)

# Transpose
print("\nTranspose of reshaped:")
print(reshaped.T)

# Ravel (similar to flatten tapi view if possible)
raveled = reshaped.ravel()
print("\nRaveled:", raveled)
```

---

## 7. Broadcasting

NumPy bisa melakukan operasi pada array dengan shape yang berbeda!

```python
# Scalar + Array
arr = np.array([1, 2, 3])
result = arr + 10
print("arr + 10:", result)  # [11 12 13]

# Array + Array (different shapes)
arr1 = np.array([[1, 2, 3], [4, 5, 6]])  # 2x3
arr2 = np.array([10, 20, 30])            # 3 (broadcasted to 2x3)

print("\narr1:")
print(arr1)
print("\narr2:")
print(arr2)
print("\narr1 + arr2:")
print(arr1 + arr2)
# [[11 22 33]
#  [14 25 36]]

# Practical example: Normalize data
data = np.array([[10, 20, 30], [40, 50, 60]])
means = np.mean(data, axis=0)  # Mean per column
print("\nMeans:", means)

normalized = data - means
print("\nNormalized (mean=0):")
print(normalized)
```

---

## 8. Linear Algebra Operations

```python
# Dot product
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

dot_product = np.dot(a, b)
print("Dot product:", dot_product)  # 1*4 + 2*5 + 3*6 = 32

# Matrix multiplication
matrix1 = np.array([[1, 2], [3, 4]])
matrix2 = np.array([[5, 6], [7, 8]])

result = np.matmul(matrix1, matrix2)
print("\nMatrix 1:")
print(matrix1)
print("\nMatrix 2:")
print(matrix2)
print("\nMatrix Product:")
print(result)
# [[19 22]
#  [43 50]]

# Transpose
print("\nTranspose of matrix1:")
print(matrix1.T)

# Inverse
from numpy.linalg import inv
inverse = inv(matrix1)
print("\nInverse of matrix1:")
print(inverse)

# Determinant
from numpy.linalg import det
determinant = det(matrix1)
print("\nDeterminant:", determinant)
```

---

## 9. Sorting & Searching

```python
arr = np.array([3, 1, 4, 1, 5, 9, 2, 6])

# Sort
sorted_arr = np.sort(arr)
print("Original:", arr)
print("Sorted:", sorted_arr)

# Argsort (indices untuk sorting)
indices = np.argsort(arr)
print("\nArgsort indices:", indices)
print("Sorted using argsort:", arr[indices])

# Unique
unique = np.unique(arr)
print("\nUnique:", unique)

# Count unique
values, counts = np.unique(arr, return_counts=True)
print("\nValues:", values)
print("Counts:", counts)

# Searching
arr = np.array([1, 2, 3, 4, 5])
print("\nArray:", arr)
print("Where arr > 2:", np.where(arr > 2))  # (array([2, 3, 4]),)
print("Values > 2:", arr[np.where(arr > 2)])  # [3 4 5]
```

---

## 10. Saving & Loading

```python
arr = np.array([1, 2, 3, 4, 5])

# Save ke file
np.save('my_array.npy', arr)
print("Saved to my_array.npy")

# Load dari file
loaded = np.load('my_array.npy')
print("\nLoaded:", loaded)

# Save multiple arrays
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
np.savez('multiple_arrays.npz', a=arr1, b=arr2)

# Load multiple arrays
data = np.load('multiple_arrays.npz')
print("\nLoaded array a:", data['a'])
print("Loaded array b:", data['b'])
```

---

## 11. Practical Machine Learning Examples

### Example 1: Data Normalization

```python
# Min-Max Normalization (0-1)
def normalize_minmax(data):
    min_val = np.min(data)
    max_val = np.max(data)

    if max_val == min_val:
        return np.zeros_like(data)

    return (data - min_val) / (max_val - min_val)

data = np.array([10, 20, 30, 40, 50])
normalized = normalize_minmax(data)

print("Original:", data)
print("Normalized:", normalized)
```

### Example 2: Standardization (Z-score)

```python
def standardize(data):
    mean = np.mean(data)
    std = np.std(data)

    if std == 0:
        return np.zeros_like(data)

    return (data - mean) / std

data = np.array([10, 20, 30, 40, 50])
standardized = standardize(data)

print("Original:", data)
print("Standardized:", standardized)
print("Mean:", np.mean(standardized))
print("Std:", np.std(standardized))
```

### Example 3: Feature Scaling untuk Multiple Features

```python
# Dataset dengan 3 features
X = np.array([
    [100, 0.5, 20],
    [200, 0.8, 30],
    [150, 0.6, 25],
    [300, 0.9, 40]
])

print("Original Data:")
print(X)

# Normalize each feature independently (axis=0)
X_normalized = (X - X.min(axis=0)) / (X.max(axis=0) - X.min(axis=0))

print("\nNormalized (0-1):")
print(X_normalized)
```

### Example 4: Distance Calculation (KNN)

```python
def euclidean_distance(a, b):
    """Hitung Euclidean distance antara dua points."""
    return np.sqrt(np.sum((a - b) ** 2))

# Data points
point1 = np.array([1, 2, 3])
point2 = np.array([4, 5, 6])

distance = euclidean_distance(point1, point2)
print(f"Distance between {point1} and {point2}: {distance:.4f}")

# Multiple points
points = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

query_point = np.array([2, 3, 4])

# Calculate distances to all points
distances = np.sqrt(np.sum((points - query_point) ** 2, axis=1))

print("\nDistances from query point:")
for i, d in enumerate(distances):
    print(f"Point {i}: {d:.4f}")

# Find k nearest neighbors
k = 2
nearest_indices = np.argsort(distances)[:k]
print(f"\n{k} nearest neighbors: indices {nearest_indices}")
```

### Example 5: One-Hot Encoding

```python
def one_hot_encode(labels, num_classes):
    """One-hot encode labels."""
    encoded = np.zeros((len(labels), num_classes))
    encoded[np.arange(len(labels)), labels] = 1
    return encoded

labels = np.array([0, 1, 2, 1, 0])
one_hot = one_hot_encode(labels, 3)

print("Original labels:", labels)
print("\nOne-hot encoded:")
print(one_hot)
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]
#  [0. 1. 0.]
#  [1. 0. 0.]]
```

---

## Latihan Praktis

### Latihan 1: Data Processing

Dengan dataset `[[10, 20, 30], [40, 50, 60], [70, 80, 90]]`:
1. Hitung mean, min, max untuk setiap kolom
2. Normalisasi data ke 0-1
3. Filter baris dimana kolom pertama > 30

### Latihan 2: Matrix Operations

1. Buat matriks identitas 5x5
2. Buat matriks random 5x5
3. Hitung hasil kali matriks identitas dengan random
4. Hitung invers dari matriks random

### Latihan 3: Feature Engineering

Dengan data points `[(1, 2), (3, 4), (5, 6)]`:
1. Convert ke NumPy array
2. Hitung jarak Euclidean antara semua pair of points
3. Cari 2 point terdekat

### Latihan 4: Data Visualization Prep

Generate random data untuk:
- 100 data points dengan 2 features
- 3 classes (0, 1, 2)
- Visualisasikan distribusi dengan scatter plot (gunakan matplotlib)

---

## Quiz

1. Apa bedanya `np.arange()` dan `np.linspace()`?
2. Apa itu broadcasting di NumPy?
3. Bagaimana cara melakukan matrix multiplication?
4. Apa perbedaan antara `.flatten()` dan `.ravel()`?

---

## Best Practices

1. **Gunakan NumPy array** bukan Python list untuk numerical data
2. **Leverage vectorized operations** untuk performance
3. **Hindari loop** dalam NumPy - gunakan vectorization
4. **Gunakan broadcasting** untuk operasi antara array dengan shape berbeda
5. **Cara slice**: `[start:stop:step]`
6. **Index dengan boolean**: `arr[arr > 5]`
7. **Gunakan axis parameter**: `axis=0` (column), `axis=1` (row)

Next: Pandas → `02_pandas.md`
