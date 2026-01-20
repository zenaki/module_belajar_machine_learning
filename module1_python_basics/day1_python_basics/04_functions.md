# Functions

Function adalah blok code yang dapat dipanggil ulang, membantu membuat code modular dan reusable.

---

## 1. Definisi Function

### Basic Function

```python
def sapa():
    print("Halo, dunia!")

# Panggil function
sapa()  # Output: Halo, dunia!
sapa()  # Output: Halo, dunia!
```

### Function dengan Parameters

```python
def sapa_nama(nama):
    print(f"Halo, {nama}!")

sapa_nama("Dendi")  # Output: Halo, Dendi!
sapa_nama("Budi")   # Output: Halo, Budi!
```

### Function dengan Multiple Parameters

```python
def kalkulator(a, b, operasi):
    if operasi == "tambah":
        return a + b
    elif operasi == "kurang":
        return a - b
    elif operasi == "kali":
        return a * b
    elif operasi == "bagi":
        return a / b
    else:
        return "Operasi tidak valid"

print(kalkulator(10, 5, "tambah"))  # 15
print(kalkulator(10, 5, "kali"))    # 50
```

### Function dengan Default Parameter

```python
def sapa_dengan_default(nama, sapaan="Halo"):
    print(f"{sapaan}, {nama}!")

sapa_dengan_default("Dendi")                  # Halo, Dendi!
sapa_dengan_default("Dendi", "Selamat Pagi")  # Selamat Pagi, Dendi!
```

### Keyword Arguments

```python
def biodata(nama, umur, kota):
    print(f"Nama: {nama}, Umur: {umur}, Kota: {kota}")

# Positional
biodata("Dendi", 25, "Jakarta")

# Keyword (urutan tidak masalah)
biodata(umur=25, kota="Jakarta", nama="Dendi")

# Mixed (keyword setelah positional)
biodata("Dendi", kota="Jakarta", umur=25)
```

### Arbitrary Arguments (*args)

```python
def jumlahkan_semua(*angka):
    total = 0
    for num in angka:
        total += num
    return total

print(jumlahkan_semua(1, 2, 3))           # 6
print(jumlahkan_semua(1, 2, 3, 4, 5, 6))  # 21
print(jumlahkan_semua(10))               # 10
```

### Arbitrary Keyword Arguments (**kwargs)

```python
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(nama="Dendi", umur=25, kota="Jakarta")
# Output:
# nama: Dendi
# umur: 25
# kota: Jakarta
```

---

## 2. Return Statement

```python
def tambah(a, b):
    return a + b

result = tambah(10, 5)
print(result)  # 15

# Function tanpa return mengembalikan None
def cetak_pesan(pesan):
    print(pesan)

x = cetak_pesan("Hello")
print(x)  # None
```

### Multiple Return Values

```python
def min_max(angka):
    return min(angka), max(angka)

min_val, max_val = min_max([1, 5, 3, 9, 2])
print(f"Min: {min_val}, Max: {max_val}")
# Output: Min: 1, Max: 9
```

### Early Return

```python
def cek_kelulusan(nilai):
    if nilai < 0 or nilai > 100:
        return "Nilai tidak valid"
    if nilai < 60:
        return "Tidak Lulus"
    return "Lulus"

print(cek_kelulusan(85))   # Lulus
print(cek_kelulusan(45))   # Tidak Lulus
print(cek_kelulusan(150))  # Nilai tidak valid
```

---

## 3. Scope (Global vs Local)

### Local Scope

```python
def my_function():
    x = 10  # Local variable
    print(f"Di dalam function: {x}")

my_function()
print(f"Di luar function: {x}")  # ❌ Error: x tidak dikenali
```

### Global Scope

```python
x = 10  # Global variable

def my_function():
    print(f"Di dalam function: {x}")  # Bisa akses global

my_function()
print(f"Di luar function: {x}")  # ✅ Output: 10
```

### global Keyword

```python
x = 10

def ubah_x():
    global x
    x = 20
    print(f"Di function: {x}")

ubah_x()  # Di function: 20
print(x)  # 20 (berubah!)
```

---

## 4. Lambda Functions

Lambda adalah anonymous function (tanpa nama) yang biasanya untuk operasi sederhana.

```python
# Cara biasa
def kuadrat(x):
    return x ** 2

# Lambda
kuadrat_lambda = lambda x: x ** 2

print(kuadrat(5))            # 25
print(kuadrat_lambda(5))     # 25
```

### Lambda dengan Multiple Parameters

```python
tambah = lambda x, y: x + y
print(tambah(10, 5))  # 15
```

### Lambda dengan sort()

```python
siswa = [
    {"nama": "Dendi", "umur": 25},
    {"nama": "Budi", "umur": 20},
    {"nama": "Cici", "umur": 28}
]

# Sort berdasarkan umur
siswa.sort(key=lambda x: x["umur"])
print(siswa)
# Output: [{'nama': 'Budi', 'umur': 20}, {'nama': 'Dendi', 'umur': 25}, {'nama': 'Cici', 'umur': 28}]
```

### Lambda di Built-in Functions

```python
# map()
angka = [1, 2, 3, 4, 5]
kuadrat = list(map(lambda x: x**2, angka))
print(kuadrat)  # [1, 4, 9, 16, 25]

# filter()
genap = list(filter(lambda x: x % 2 == 0, angka))
print(genap)  # [2, 4]

# reduce()
from functools import reduce
total = reduce(lambda x, y: x + y, angka)
print(total)  # 15
```

---

## 5. Recursion

Function yang memanggil dirinya sendiri.

```python
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120
# 5 * 4 * 3 * 2 * 1 = 120
```

### Fibonacci dengan Recursion

```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print([fibonacci(i) for i in range(10)])
# [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

⚠️ **Catatan**: Recursion bisa menyebabkan stack overflow jika terlalu dalam.

---

## 6. Docstrings

Dokumentasi function menggunakan triple quotes.

```python
def hitung_luas_persegi(sisi):
    """
    Hitung luas persegi.

    Parameters:
    -----------
    sisi : float
        Panjang sisi persegi

    Returns:
    --------
    float
        Luas persegi

    Example:
    --------
    >>> hitung_luas_persegi(5)
    25
    """
    return sisi ** 2

# Akses docstring
print(hitung_luas_persegi.__doc__)
```

---

## 7. Type Hints (Python 3.5+)

```python
def tambah(a: int, b: int) -> int:
    """Tambah dua integer."""
    return a + b

def sapa_nama(nama: str, sapaan: str = "Halo") -> str:
    """Seseorang dengan nama tertentu."""
    return f"{sapaan}, {nama}!"

def process_data(data: list) -> dict:
    """Process list data dan return dict."""
    return {"result": sum(data), "count": len(data)}

# Type hints untuk complex types
from typing import List, Dict, Optional

def filter_angka(angka: List[int], min_val: int) -> List[int]:
    """Filter angka yang >= min_val."""
    return [x for x in angka if x >= min_val]

def get_user_info(user_id: int) -> Optional[Dict[str, any]]:
    """Get user info, return None jika tidak ditemukan."""
    users = {1: {"nama": "Dendi"}, 2: {"nama": "Budi"}}
    return users.get(user_id)
```

---

## 8. Practical Machine Learning Functions

### Function untuk Data Preprocessing

```python
def normalize_data(data):
    """
    Normalize data ke range 0-1.

    Parameters:
    -----------
    data : list
        List of numeric values

    Returns:
    --------
    list
        Normalized values
    """
    min_val = min(data)
    max_val = max(data)

    if max_val == min_val:
        return [0.0 for _ in data]

    return [(x - min_val) / (max_val - min_val) for x in data]

data = [10, 20, 30, 40, 50]
normalized = normalize_data(data)
print(normalized)
# Output: [0.0, 0.25, 0.5, 0.75, 1.0]
```

### Function untuk Model Evaluation

```python
def calculate_metrics(y_true, y_pred):
    """
    Hitung evaluation metrics untuk classification.

    Parameters:
    -----------
    y_true : list
        Actual values
    y_pred : list
        Predicted values

    Returns:
    --------
    dict
        Dictionary containing accuracy, precision, recall
    """
    correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
    accuracy = correct / len(y_true)

    # True Positive, False Positive, False Negative
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall
    }

y_true = [1, 0, 1, 1, 0, 1]
y_pred = [1, 0, 0, 1, 0, 1]

metrics = calculate_metrics(y_true, y_pred)
print(metrics)
```

### Function untuk Feature Engineering

```python
def create_features(data: dict) -> dict:
    """
    Create new features from existing data.

    Parameters:
    -----------
    data : dict
        Raw data

    Returns:
    --------
    dict
        Data dengan additional features
    """
    result = data.copy()

    # Calculate age group
    age = data.get("age", 0)
    if age < 18:
        result["age_group"] = "minor"
    elif age < 30:
        result["age_group"] = "young_adult"
    elif age < 60:
        result["age_group"] = "adult"
    else:
        result["age_group"] = "senior"

    # Calculate income per household member
    income = data.get("income", 0)
    household_size = data.get("household_size", 1)
    result["income_per_member"] = income / household_size

    return result

data = {"age": 25, "income": 5000000, "household_size": 3}
features = create_features(data)
print(features)
```

---

## 9. Error Handling dalam Function

### try-except

```python
def safe_divide(a, b):
    """Pembagian dengan error handling."""
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Tidak bisa bagi dengan nol"
    except TypeError:
        return "Error: Input harus angka"

print(safe_divide(10, 2))   # 5.0
print(safe_divide(10, 0))   # Error: Tidak bisa bagi dengan nol
print(safe_divide(10, "a")) # Error: Input harus angka
```

### Raise Exception

```python
def validate_age(age):
    """Validasi umur harus >= 0 dan <= 120."""
    if age < 0:
        raise ValueError("Umur tidak bisa negatif")
    if age > 120:
        raise ValueError("Umur tidak realistis")
    return True

try:
    validate_age(-5)
except ValueError as e:
    print(f"Error: {e}")
```

---

## 10. Decorators (Advanced)

Decorator adalah function yang mengubah function lain.

```python
def timer(func):
    """Decorator untuk menghitung waktu eksekusi."""
    def wrapper(*args, **kwargs):
        import time
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def training_loop():
    """Simulasi training loop."""
    total = 0
    for i in range(1000000):
        total += i
    return total

training_loop()
# Output: training_loop took 0.0834 seconds
```

---

## Latihan Praktis

### Latihan 1: Kalkulator Scientific

Buat function scientific_calculator yang:
- Parameter: angka1, angka2, operasi
- Mendukung: tambah, kurang, kali, bagi, pangkat, akar (sqrt)
- Handle error untuk pembagian dengan nol dan akar negatif
- Return hasil atau pesan error

### Latihan 2: Data Validation

Buat function validate_data yang:
- Parameter: dict data
- Validasi: ada field "email", "umur" >= 18
- Return True jika valid, False jika tidak
- Return list error jika ada field yang invalid

### Latihan 3: Feature Scaling

Buat function scale_features yang:
- Parameter: list angka dan type scaling ("minmax", "standard")
- MinMax: scale ke 0-1
- Standard: z-score (mean=0, std=1)
- Return scaled data

### Latihan 4: Cross-Validation Simulation

Buat function cross_validation yang:
- Parameter: data, k (number of folds)
- Split data menjadi k folds
- Return list train-test splits

---

## Quiz

1. Apa bedanya `*args` dan `**kwargs`?
2. Kapan sebaiknya menggunakan lambda function?
3. Apa itu scope dalam function?
4. Bagaimana cara membuat function yang bisa mengembalikan multiple values?

---

## Best Practices

1. **Nama function yang jelas**: gunakan verb (action), misal `calculate_mean()` bukan `mean()`
2. **Single Responsibility**: satu function hanya melakukan satu hal
3. **Gunakan docstring**: dokumentasi lengkap untuk function penting
4. **Limit parameters**: idealnya maksimal 5 parameters
5. **Gunakan default values**: untuk optional parameters
6. **Type hints**: untuk kode yang lebih jelas dan IDE support
7. **Error handling**: handle exceptions yang mungkin terjadi
8. **Avoid global variables**: prefer parameters dan return values

---

## Summary Table: Function Concepts

| Concept | Syntax | Use Case |
|---------|--------|----------|
| Basic function | `def func():` | Reusable code blocks |
| Multiple params | `def func(a, b, c):` | Function dengan beberapa inputs |
| Default params | `def func(a, b=10):` | Optional parameters |
| *args | `def func(*args):` | Variable number of arguments |
| **kwargs | `def func(**kwargs):` | Variable keyword arguments |
| Lambda | `lambda x: x**2` | Simple, one-line functions |
| Docstring | `"""Documentation"""` | Function documentation |
| Type hints | `def func(x: int) -> int:` | Type annotations |

Next: Day 2 - Python untuk Data Science → `/day2_python_for_data_science/`
