# Control Flow

Control flow mengatur alur eksekusi program berdasarkan kondisi dan perulangan.

---

## 1. Conditional Statements

### if Statement

```python
umur = 20

if umur >= 18:
    print("Anda sudah dewasa")
    print("Bisa mengemudi")
```

⚠️ **Ingat**: Gunakan 4 spasi untuk indentation!

### if-else Statement

```python
umur = 15

if umur >= 18:
    print("Dewasa")
else:
    print("Belum dewasa")
```

### if-elif-else Statement

```python
nilai = 85

if nilai >= 90:
    print("A")
elif nilai >= 80:
    print("B")
elif nilai >= 70:
    print("C")
elif nilai >= 60:
    print("D")
else:
    print("E")

# Output: B
```

### Nested if

```python
umur = 25
punya_sim = False

if umur >= 18:
    if punya_sim:
        print("Boleh mengemudi")
    else:
        print("Umur cukup tapi belum punya SIM")
else:
    print("Belum cukup umur")
```

### Multiple Conditions

```python
umur = 25
punya_sim = True
punya_mobil = False

# AND operator: semua harus True
if umur >= 18 and punya_sim and punya_mobil:
    print("Siap mengemudi sendiri")
else:
    print("Masih kurang sesuatu")

# OR operator: salah satu True sudah cukup
if umur >= 18 or punya_sim:
    print("Salah satu syarat terpenuhi")

# Complex conditions
if (umur >= 18 and punya_sim) or (umur >= 21 and punya_mobil):
    print("Bisa pergi ke sana")
```

### Conditional Expression (Ternary Operator)

```python
umur = 20
status = "Dewasa" if umur >= 18 else "Anak-anak"
print(status)  # Dewasa
```

### Practical Example untuk ML:

```python
accuracy = 0.92

if accuracy >= 0.9:
    model_quality = "Excellent"
    deploy = True
elif accuracy >= 0.8:
    model_quality = "Good"
    deploy = True
elif accuracy >= 0.7:
    model_quality = "Fair"
    deploy = False  # perlu improvement
else:
    model_quality = "Poor"
    deploy = False  # perlu rebuild

print(f"Model Quality: {model_quality}")
print(f"Deploy: {deploy}")
```

---

## 2. Loops

### for Loop

Iterate melalui sequence (list, string, tuple, dll).

```python
buah = ["apel", "jeruk", "mangga"]

for item in buah:
    print(item)
```

### range() Function

```python
# range(stop): 0 sampai stop-1
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# range(start, stop): start sampai stop-1
for i in range(2, 6):
    print(i)  # 2, 3, 4, 5

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8
```

### Loop dengan Enumerate

```python
buah = ["apel", "jeruk", "mangga"]

for index, value in enumerate(buah):
    print(f"Index {index}: {value}")
```

### Loop dengan Dictionary

```python
siswa = {
    "nama": "Dendi",
    "umur": 25,
    "kota": "Jakarta"
}

# Loop keys
for key in siswa:
    print(key)

# Loop values
for value in siswa.values():
    print(value)

# Loop key-value pairs
for key, value in siswa.items():
    print(f"{key}: {value}")
```

### String dalam Loop

```python
teks = "Python"

for huruf in teks:
    print(huruf)
```

### break dan continue

```python
# break: keluar dari loop
for i in range(10):
    if i == 5:
        break
    print(i)  # 0, 1, 2, 3, 4

# continue: skip iterasi sekarang
for i in range(5):
    if i == 2:
        continue
    print(i)  # 0, 1, 3, 4
```

### for-else Statement

```python
# else dijalankan jika loop selesai tanpa break
for i in range(5):
    print(i)
else:
    print("Loop selesai!")

# Dengan break
for i in range(5):
    if i == 3:
        break
    print(i)
else:
    print("Ini tidak akan dieksekusi karena ada break")
```

### Practical Example untuk ML: Training Loop Simulation

```python
epochs = 10
loss_history = []

for epoch in range(epochs):
    # Simulasi training loss
    loss = 1.0 - (epoch * 0.08) + (0.01 if epoch % 2 == 0 else -0.01)
    loss_history.append(loss)

    print(f"Epoch {epoch + 1}/{epochs} - Loss: {loss:.4f}")

    # Early stopping (stop jika loss < 0.3)
    if loss < 0.3:
        print(f"Early stopping at epoch {epoch + 1}")
        break

print("\nFinal Loss:", loss_history[-1])
```

---

## 3. while Loop

Execute selama kondisi True.

```python
count = 0

while count < 5:
    print(count)
    count += 1
```

⚠️ **Waspada Infinite Loop!**

```python
# ❌ Infinite loop
# while True:
#     print("Ini akan berjalan selamanya!")

# ✅ Cara berhentinya
while True:
    user_input = input("Ketik 'quit' untuk keluar: ")
    if user_input == 'quit':
        break
```

### Practical Example: Input Validation

```python
# Validasi input harus angka positif
while True:
    try:
        angka = float(input("Masukkan angka positif: "))
        if angka > 0:
            print(f"Valid! Angka: {angka}")
            break
        else:
            print("Angka harus positif!")
    except ValueError:
        print("Input tidak valid! Harap masukkan angka.")
```

---

## 4. Loop Control Statements

### pass Statement

Placeholder untuk code kosong.

```python
for i in range(5):
    if i == 2:
        pass  # do nothing
    print(i)
```

### else dalam while Loop

```python
count = 0

while count < 3:
    print(count)
    count += 1
else:
    print("Loop selesai!")
```

---

## 5. Advanced Loop Patterns

### List Comprehension Review

```python
# Cara biasa
kuadrat = []
for x in range(10):
    kuadrat.append(x**2)

# List comprehension
kuadrat = [x**2 for x in range(10)]

# Dengan kondisi
genap = [x for x in range(10) if x % 2 == 0]

# Nested loops dalam comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flatten = [item for row in matrix for item in row]
print(flatten)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

### Dictionary Comprehension

```python
# Buat dictionary dari dua lists
keys = ["nama", "umur", "kota"]
values = ["Dendi", 25, "Jakarta"]

data = {k: v for k, v in zip(keys, values)}
print(data)  # {'nama': 'Dendi', 'umur': 25, 'kota': 'Jakarta'}

# Hanya nilai genap
angka = {x: x**2 for x in range(10) if x % 2 == 0}
print(angka)  # {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}
```

### zip() Function

Iterate multiple sequences bersamaan.

```python
nama = ["Dendi", "Budi", "Cici"]
umur = [25, 24, 23]

for n, u in zip(nama, umur):
    print(f"{n} berumur {u}")
```

---

## 6. Practical Machine Learning Examples

### Example 1: Data Preprocessing Loop

```python
# Simulasi data dengan missing values
data = [10, 20, None, 40, None, 60]

# Handle missing values dengan mean
valid_data = [x for x in data if x is not None]
mean = sum(valid_data) / len(valid_data)

cleaned_data = []
for item in data:
    if item is None:
        cleaned_data.append(mean)
    else:
        cleaned_data.append(item)

print("Original:", data)
print("Cleaned:", cleaned_data)
```

### Example 2: Model Selection Loop

```python
models = [
    {"name": "Linear Regression", "accuracy": 0.85, "time": 0.5},
    {"name": "Decision Tree", "accuracy": 0.82, "time": 0.3},
    {"name": "Random Forest", "accuracy": 0.88, "time": 1.2},
    {"name": "SVM", "accuracy": 0.86, "time": 0.8}
]

# Cari model terbaik berdasarkan accuracy
best_model = models[0]
for model in models:
    if model["accuracy"] > best_model["accuracy"]:
        best_model = model

print("Model Terbaik:", best_model["name"])
print("Accuracy:", best_model["accuracy"])
```

### Example 3: Feature Selection

```python
features = {
    "age": 0.95,
    "income": 0.82,
    "education": 0.75,
    "location": 0.60,
    "favorite_color": 0.35
}

# Hanya pilih features dengan importance > 0.7
selected_features = {k: v for k, v in features.items() if v > 0.7}

print("Selected Features:", selected_features.keys())
```

### Example 4: Batch Processing

```python
# Simulasi processing dalam batches
data_size = 100
batch_size = 20

for batch_start in range(0, data_size, batch_size):
    batch_end = min(batch_start + batch_size, data_size)
    batch = list(range(batch_start, batch_end))

    print(f"Processing batch {batch_start}-{batch_end}: {batch}")
```

---

## Latihan Praktis

### Latihan 1: Grade Calculator

Buat program yang:
1. Input nilai dari user (0-100)
2. Output grade dengan aturan:
   - A: 90-100
   - B: 80-89
   - C: 70-79
   - D: 60-69
   - E: 0-59
3. Validasi input harus angka

### Latihan 2: Prime Number Checker

Buat program yang:
1. Input angka dari user
2. Cek apakah angka tersebut prima
3. Output "Prima" atau "Bukan Prima"

### Latihan 3: Data Cleaning

Dengan data `[10, 20, None, 40, None, 60, "abc", 70]`:
1. Hapus None
2. Hapus string
3. Hitung mean dari angka yang tersisa
4. Ganti None dengan mean tersebut

### Latihan 4: FizzBuzz

Print angka 1-100 dengan aturan:
- "Fizz" jika kelipatan 3
- "Buzz" jika kelipatan 5
- "FizzBuzz" jika kelipatan 3 dan 5
- Angka biasa jika tidak keduanya

---

## Quiz

1. Apa bedanya `break` dan `continue`?
2. Kapan kita gunakan `while` loop vs `for` loop?
3. Apa yang terjadi jika kita lupa menambah increment dalam `while` loop?
4. Bagaimana cara membuat dictionary dari dua lists dengan zip?

---

## Best Practices

1. **Gunakan for loop** jika jumlah iterasi diketahui atau iterate sequence
2. **Gunakan while loop** jika tidak diketahui kapan harus berhenti
3. **Hindari infinite loop** - selalu ada kondisi stop yang jelas
4. **Konsisten dengan indentation** - gunakan 4 spasi
5. **Gunakan list comprehension** untuk loop yang sederhana dan pythonic
6. **Limit nested loops** - maksimal 2-3 level untuk readability

Next: Functions → `04_functions.md`
