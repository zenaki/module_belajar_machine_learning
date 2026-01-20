# Variables dan Data Types

## Variables

Variable adalah tempat menyimpan data di memori computer dengan nama tertentu.

### Aturan Penamaan Variable:

1. **Hanya huruf, angka, dan underscore (_):**
   ```python
   valid_1 = "OK"
   invalid-1 = "Error"  # ❌ Menggunakan tanda minus
   ```

2. **Tidak boleh dimulai dengan angka:**
   ```python
   nama1 = "OK"
   1nama = "Error"  # ❌ Dimulai dengan angka
   ```

3. **Case sensitive:**
   ```python
   nama = "Dendi"
   Nama = "Budi"
   print(nama)  # Output: Dendi
   print(Nama)  # Output: Budi
   ```

4. **Jangan gunakan Python keywords:**
   ```python
   # ❌ Error: 'if' adalah keyword
   if = "test"
   ```

Keywords Python: `False, None, True, and, as, assert, break, class, continue, def, del, elif, else, except, finally, for, from, global, if, import, in, is, lambda, nonlocal, not, or, pass, raise, return, try, while, with, yield`

### Best Practices Penamaan Variable:

```python
# ✅ Good: snake_case
nama_lengkap = "Dendi Gema"
umur_karyawan = 25
total_gaji = 5000000

# ❌ Bad: camelCase (Java style)
namaLengkap = "Dendi Gema"

# ❌ Bad: single letter (kecuali di loop)
x = "Dendi"
n = "Gema"
```

### Assignment Multiple:

```python
# Assign multiple sekaligus
a, b, c = 1, 2, 3
print(a, b, c)  # 1 2 3

# Assign sama value ke multiple variable
x = y = z = 0
print(x, y, z)  # 0 0 0
```

---

## Data Types

### 1. Numeric Types

#### Integer (int): Bilangan bulat
```python
umur = 25
jumlah_barang = 100
nilai = -5
print(type(umur))  # <class 'int'>
```

#### Float: Bilangan desimal
```python
harga = 15.99
pi = 3.14159
suhu = -0.5
print(type(harga))  # <class 'float'>
```

#### Operasi Matematika:
```python
x = 10
y = 3

print(x + y)  # 13  (penjumlahan)
print(x - y)  # 7   (pengurangan)
print(x * y)  # 30  (perkalian)
print(x / y)  # 3.3333333333333335  (pembagian, hasil float)
print(x // y) # 3   (floor division, hasil integer)
print(x % y)  # 1   (modulus/sisa bagi)
print(x ** y) # 1000 (pangkat)
```

#### Konversi Numeric:
```python
x = 10.5
y = "20"

# ke int
print(int(x))      # 10 (dibulatkan ke bawah)
print(int(y))      # 20

# ke float
print(float(x))    # 10.5
print(float(y))    # 20.0
```

---

### 2. String (str)

String adalah urutan karakter, ditulis dalam tanda kutip.

```python
nama = "Dendi"
pesan = 'Halo dunia!'
teks_panjang = """Ini adalah teks
yang bisa memiliki
multiple baris"""
```

#### String Operations:

```python
s1 = "Halo"
s2 = "Dunia"

# Concatenation (gabung)
print(s1 + " " + s2)  # Halo Dunia

# Repetition (ulang)
print(s1 * 3)  # HaloHaloHalo

# Slicing (mengambil bagian)
text = "Machine Learning"
print(text[0])        # M
print(text[0:7])     # Machine
print(text[-9:])     # Learning
print(text[::2])     # MhneLrnig (setiap 2 karakter)
```

#### String Methods penting untuk ML:

```python
text = "  Machine Learning adalah COOL  "

# Remove whitespace
print(text.strip())           # "Machine Learning adalah COOL"
print(text.lower())           # "machine learning adalah cool"
print(text.upper())           # "MACHINE LEARNING ADALAH COOL"

# Replace
print(text.replace(" ", "_")) # "__Machine_Learning_adalah_COOL__"

# Split (berguna untuk NLP)
kalimat = "saya belajar machine learning"
print(kalimat.split())       # ['saya', 'belajar', 'machine', 'learning']

# Check
print("Learning" in text)     # True
print(text.startswith("M"))  # True
print(text.endswith("!"))    # False
```

#### String Formatting:

```python
nama = "Dendi"
umur = 25

# f-string (Python 3.6+)
print(f"Halo {nama}, umurmu {umur} tahun")

# format()
print("Halo {}, umurmu {} tahun".format(nama, umur))

# dengan formatting number
pi = 3.14159
print(f"Pi: {pi:.2f}")  # Pi: 3.14
```

---

### 3. Boolean (bool)

Hanya dua nilai: `True` atau `False`

```python
is_active = True
is_complete = False
has_data = True
print(type(is_active))  # <class 'bool'>
```

#### Boolean Operations:

```python
x = 10
y = 5

# Comparison operators
print(x > y)   # True
print(x < y)   # False
print(x == y)  # False (sama dengan)
print(x != y)  # True (tidak sama dengan)
print(x >= y)  # True
print(x <= y)  # False

# Logical operators
a = True
b = False
print(a and b)  # False
print(a or b)   # True
print(not a)    # False
```

---

### 4. List

Collection yang ordered dan mutable (bisa diubah).

```python
buah = ["apel", "jeruk", "mangga"]
angka = [1, 2, 3, 4, 5]
campuran = [1, "dua", 3.0, True]
print(type(buah))  # <class 'list'>
```

#### List Operations:

```python
# Access elements
buah = ["apel", "jeruk", "mangga", "pisang"]
print(buah[0])      # apel (index pertama)
print(buah[-1])     # pisang (index terakhir)
print(buah[1:3])    # ['jeruk', 'mangga'] (slice)

# Modify
buah[1] = "nanas"
print(buah)  # ['apel', 'nanas', 'mangga', 'pisang']

# Add elements
buah.append("anggur")       # tambah di akhir
buah.insert(1, "stroberi")  # tambah di index 1
buah.extend(["semangka"])    # tambah multiple

# Remove elements
buah.remove("mangga")  # hapus by value
buah.pop(0)            # hapus by index (default terakhir)
del buah[1]            # hapus by index

# Other operations
print(len(buah))           # jumlah elemen
print("apel" in buah)      # True
buah.sort()                # urutkan
buah.reverse()             # balik urutan
buah.count("apel")         # hitung kemunculan
buah.index("jeruk")        # cari index
```

#### List Comprehensions (Pythonic!):

```python
# Cara tradisional
kuadrat = []
for x in range(5):
    kuadrat.append(x**2)

# List comprehension
kuadrat = [x**2 for x in range(5)]
print(kuadrat)  # [0, 1, 4, 9, 16]

# Dengan kondisi
genap = [x for x in range(10) if x % 2 == 0]
print(genap)  # [0, 2, 4, 6, 8]
```

---

### 5. Dictionary

Collection yang menyimpan data dalam key-value pairs.

```python
siswa = {
    "nama": "Dendi",
    "umur": 25,
    "kota": "Jakarta",
    "nilai": [85, 90, 88]
}
print(type(siswa))  # <class 'dict'>
```

#### Dictionary Operations:

```python
siswa = {
    "nama": "Dendi",
    "umur": 25,
    "kota": "Jakarta"
}

# Access values
print(siswa["nama"])         # Dendi
print(siswa.get("umur"))     # 25
print(siswa.get("email", "N/A"))  # N/A (default jika tidak ada)

# Modify/Add
siswa["umur"] = 26           # update
siswa["email"] = "d@mail.com"  # add new

# Remove
del siswa["kota"]
nilai = siswa.pop("umur")   # hapus dan ambil value

# Iterate
for key in siswa:
    print(key, siswa[key])

for key, value in siswa.items():
    print(f"{key}: {value}")

# Dictionary methods
print(siswa.keys())      # dict_keys(['nama', 'email'])
print(siswa.values())    # dict_values(['Dendi', 'd@mail.com'])
print(siswa.items())     # dict_items([('nama', 'Dendi'), ('email', 'd@mail.com')])
print(len(siswa))        # 2
```

#### Nested Dictionary (penting untuk JSON data):

```python
data = {
    "siswa": [
        {"nama": "Dendi", "umur": 25, "nilai": 85},
        {"nama": "Budi", "umur": 24, "nilai": 90}
    ],
    "kelas": "Data Science"
}

# Access nested
print(data["siswa"][0]["nama"])  # Dendi
```

---

### 6. Tuple

Collection yang ordered tapi **immutable** (tidak bisa diubah).

```python
koordinat = (10, 20)
warna_rgb = (255, 128, 0)
```

```python
# Access (sama seperti list)
print(koordinat[0])  # 10

# Cannot modify
koordinat[0] = 15  # ❌ TypeError

# Unpacking
x, y = koordinat
print(x, y)  # 10 20

# Single element tuple (butuh koma!)
satu_elemen = (1,)  # ini tuple
bukan_tuple = (1)    # ini integer
```

**Kapan pakai tuple?**
- Data yang tidak boleh berubah
- Lebih memory-efficient
- Kunci dictionary (karena immutable)
- Multiple return values dari function

---

### 7. Set

Collection yang unordered dan tidak mengizinkan duplikat.

```python
angka = {1, 2, 3, 3, 2, 1}
print(angka)  # {1, 2, 3} (duplikat hilang)
```

```python
# Set operations
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A | B)  # Union: {1, 2, 3, 4, 5, 6}
print(A & B)  # Intersection: {3, 4}
print(A - B)  # Difference: {1, 2}
```

---

## Type Conversion (Casting)

```python
# String -> Number
print(int("123"))       # 123
print(float("3.14"))    # 3.14

# Number -> String
print(str(100))         # "100"

# List -> String (dan sebaliknya)
print(list("hello"))   # ['h', 'e', 'l', 'l', 'o']
print("".join(['a', 'b', 'c']))  # "abc"

# String -> List
print("1,2,3".split(","))  # ['1', '2', '3']
```

⚠️ **Perhatian error casting:**
```python
print(int("abc"))  # ❌ ValueError: invalid literal for int()
```

---

## Dynamic Typing

Python adalah dynamically typed language - variable tidak memiliki tipe tetap.

```python
x = 10          # int
print(type(x))

x = "Sekarang string"  # str
print(type(x))

x = [1, 2, 3]          # list
print(type(x))
```

---

## Latihan Praktis

### Latihan 1: Data Siswa

Buat program yang:
1. Simpan data siswa (nama, umur, nilai_math, nilai_science) dalam dictionary
2. Hitung rata-rata nilai
3. Print semua data dengan format rapi

### Latihan 2: List Operations

1. Buat list berisi 10 angka random
2. Filter hanya angka genap dengan list comprehension
3. Hitung kuadrat dari setiap angka
4. Urutkan hasilnya

### Latihan 3: String Processing

1. Dapatkan kalimat dari user input
2. Ubah ke lowercase
3. Hitung jumlah kata
4. Print kata-kata yang unik (gunakan set)

## Quiz Singkat

1. Apa bedanya list dan tuple?
2. Bagaimana cara menghapus element dari dictionary?
3. Apa yang terjadi jika kita mencoba mengubah tuple?
4. Bagaimana cara membuat list dari string "1,2,3,4,5"?

---

## Summary

| Type | Description | Mutable | Example |
|------|-------------|----------|---------|
| `int` | Integer | - | `42` |
| `float` | Decimal | - | `3.14` |
| `str` | Text | - | `"Hello"` |
| `bool` | True/False | - | `True` |
| `list` | Ordered collection | ✅ | `[1, 2, 3]` |
| `tuple` | Ordered collection | ❌ | `(1, 2, 3)` |
| `dict` | Key-value pairs | ✅ | `{"a": 1}` |
| `set` | Unique values | ✅ | `{1, 2, 3}` |

Next: Control Flow → `03_control_flow.md`
