# Latihan Hari 1: Python Basics

"""
Jalankan latihan satu per satu untuk memahami konsep dasar Python.
Jangan langsung copy-paste, ketik sendiri untuk pembelajaran!
"""

# ========================================
# LATIHAN 1: Variables dan Data Types
# ========================================

print("=" * 50)
print("LATIHAN 1: Variables dan Data Types")
print("=" * 50)

# 1. Buat variable untuk menyimpan data diri Anda
nama = "Masukkan nama Anda"
umur = 25  # ganti dengan umur Anda
kota = "Jakarta"  # ganti dengan kota Anda
tinggi = 1.75  # dalam meter

print(f"Nama: {nama}")
print(f"Umur: {umur}")
print(f"Kota: {kota}")
print(f"Tinggi: {tinggi}")

# 2. Cek tipe data
print(f"\nTipe data nama: {type(nama)}")
print(f"Tipe data umur: {type(umur)}")
print(f"Tipe data tinggi: {type(tinggi)}")

# 3. Operasi matematika
gaji = 5000000
bonus = 500000
total_gaji = gaji + bonus

print(f"\nGaji: Rp {gaji:,}")
print(f"Bonus: Rp {bonus:,}")
print(f"Total: Rp {total_gaji:,}")

# 4. List operations
buah = ["apel", "jeruk", "mangga", "pisang"]
print(f"\nBuah: {buah}")
print(f"Buah pertama: {buah[0]}")
print(f"Buah terakhir: {buah[-1]}")
print(f"2 buah pertama: {buah[:2]}")

# 5. Dictionary operations
siswa = {
    "nama": "Dendi",
    "umur": 25,
    "jurusan": "Teknik",
    "nilai": [85, 90, 88]
}

print(f"\nData Siswa:")
for key, value in siswa.items():
    print(f"  {key}: {value}")

# Hitung rata-rata nilai
rata_rata = sum(siswa["nilai"]) / len(siswa["nilai"])
print(f"\nRata-rata nilai: {rata_rata:.2f}")

# ========================================
# LATIHAN 2: Conditional Statements
# ========================================

print("\n" + "=" * 50)
print("LATIHAN 2: Conditional Statements")
print("=" * 50)

# 1. Grade Calculator
nilai = 85  # coba ganti nilainya

if nilai >= 90:
    grade = "A"
elif nilai >= 80:
    grade = "B"
elif nilai >= 70:
    grade = "C"
elif nilai >= 60:
    grade = "D"
else:
    grade = "E"

print(f"\nNilai: {nilai}")
print(f"Grade: {grade}")

# 2. Cek kelulusan
umur = 20  # coba ganti nilainya
punya_sim = False  # coba ganti ke True

if umur >= 18:
    if punya_sim:
        print("\nBoleh mengemudi sendiri!")
    else:
        print("\nUmur cukup, tapi belum punya SIM")
else:
    print("\nBelum cukup umur")

# 3. Model quality check
accuracy = 0.92  # coba ganti nilainya

if accuracy >= 0.95:
    quality = "Excellent"
    action = "Ready to deploy"
elif accuracy >= 0.85:
    quality = "Very Good"
    action = "Deploy with monitoring"
elif accuracy >= 0.75:
    quality = "Good"
    action = "Deploy after more testing"
elif accuracy >= 0.60:
    quality = "Fair"
    action = "Need improvement"
else:
    quality = "Poor"
    action = "Redo model training"

print(f"\nAccuracy: {accuracy:.2f}")
print(f"Quality: {quality}")
print(f"Action: {action}")

# ========================================
# LATIHAN 3: Loops
# ========================================

print("\n" + "=" * 50)
print("LATIHAN 3: Loops")
print("=" * 50)

# 1. Print angka 1-10
print("\nAngka 1-10:")
for i in range(1, 11):
    print(i, end=" ")
print()

# 2. Genap dan Ganjil
print("\nGenap 0-10:")
for i in range(0, 11, 2):
    print(i, end=" ")
print()

print("\nGanjil 1-10:")
for i in range(1, 11, 2):
    print(i, end=" ")
print()

# 3. List dengan enumerate
buah = ["apel", "jeruk", "mangga", "pisang"]
print("\nIndex buah:")
for index, buah_item in enumerate(buah):
    print(f"  {index}: {buah_item}")

# 4. Dictionary loop
siswa = {
    "Dendi": 25,
    "Budi": 24,
    "Cici": 23
}

print("\nData siswa:")
for nama, umur in siswa.items():
    print(f"  {nama}: {umur} tahun")

# 5. Training loop simulation
print("\nTraining Simulation:")
loss_history = []
for epoch in range(10):
    loss = 1.0 - (epoch * 0.08) + (0.01 if epoch % 2 == 0 else -0.01)
    loss_history.append(loss)

    status = "✓" if loss < 0.3 else " "
    print(f"  Epoch {epoch+1:2d}: Loss = {loss:.4f} {status}")

    if loss < 0.3:
        print(f"  Early stopping at epoch {epoch+1}")
        break

print(f"\nFinal Loss: {loss_history[-1]:.4f}")

# ========================================
# LATIHAN 4: List Comprehension
# ========================================

print("\n" + "=" * 50)
print("LATIHAN 4: List Comprehension")
print("=" * 50)

# 1. Kuadrat angka 0-9
kuadrat = [x**2 for x in range(10)]
print(f"\nKuadrat 0-9: {kuadrat}")

# 2. Angka genap 0-20
genap = [x for x in range(21) if x % 2 == 0]
print(f"Genap 0-20: {genap}")

# 3. Angka yang habis dibagi 3 atau 5
divisible = [x for x in range(1, 31) if x % 3 == 0 or x % 5 == 0]
print(f"Divisible by 3 or 5: {divisible}")

# 4. String operations
nama_siswa = ["Dendi", "Budi", "Cici", "Dewi", "Eko"]
nama_panjang = [nama for nama in nama_siswa if len(nama) > 4]
print(f"\nNama > 4 huruf: {nama_panjang}")

# 5. Dictionary comprehension
angka = range(5)
dict_kuadrat = {x: x**2 for x in angka}
print(f"\nDictionary kuadrat: {dict_kuadrat}")

# ========================================
# LATIHAN 5: Functions
# ========================================

print("\n" + "=" * 50)
print("LATIHAN 5: Functions")
print("=" * 50)

# 1. Function sederhana
def sapa(nama):
    return f"Halo, {nama}!"

print(f"\n{sapa('Dendi')}")

# 2. Function dengan multiple parameters
def kalkulator(a, b, operasi):
    if operasi == "tambah":
        return a + b
    elif operasi == "kurang":
        return a - b
    elif operasi == "kali":
        return a * b
    elif operasi == "bagi":
        if b != 0:
            return a / b
        return "Error: Pembagian dengan nol"
    else:
        return "Operasi tidak valid"

print(f"\n10 + 5 = {kalkulator(10, 5, 'tambah')}")
print(f"10 - 5 = {kalkulator(10, 5, 'kurang')}")
print(f"10 * 5 = {kalkulator(10, 5, 'kali')}")
print(f"10 / 5 = {kalkulator(10, 5, 'bagi')}")
print(f"10 / 0 = {kalkulator(10, 0, 'bagi')}")

# 3. Function dengan default parameter
def biodata(nama, umur, kota="Jakarta"):
    return f"Nama: {nama}, Umur: {umur}, Kota: {kota}"

print(f"\n{biodata('Dendi', 25)}")
print(f"{biodata('Budi', 24, 'Bandung')}")

# 4. Function dengan *args
def jumlahkan_semua(*angka):
    return sum(angka)

print(f"\n1 + 2 + 3 + 4 + 5 = {jumlahkan_semua(1, 2, 3, 4, 5)}")

# 5. Lambda functions
kuadrat_lambda = lambda x: x**2
print(f"\n5^2 = {kuadrat_lambda(5)}")

# Sort dengan lambda
siswa = [
    {"nama": "Dendi", "umur": 25},
    {"nama": "Budi", "umur": 20},
    {"nama": "Cici", "umur": 28}
]

siswa.sort(key=lambda x: x["umur"])
print("\nSiswa diurutkan berdasarkan umur:")
for s in siswa:
    print(f"  {s['nama']}: {s['umur']} tahun")

# 6. Function untuk data processing
def calculate_stats(data):
    """Hitung statistik dasar dari list angka."""
    if not data:
        return None

    return {
        "min": min(data),
        "max": max(data),
        "mean": sum(data) / len(data),
        "count": len(data)
    }

data_angka = [10, 20, 30, 40, 50]
stats = calculate_stats(data_angka)

print(f"\nStatistik data {data_angka}:")
for key, value in stats.items():
    print(f"  {key}: {value}")

# ========================================
# LATIHAN 6: Mini Projects
# ========================================

print("\n" + "=" * 50)
print("LATIHAN 6: Mini Projects")
print("=" * 50)

# Mini Project 1: Data Processing Pipeline
def process_data_pipeline(raw_data):
    """Proses data mentah menjadi data yang bersih."""
    # 1. Hapus None
    step1 = [x for x in raw_data if x is not None]

    # 2. Hapus string
    step2 = [x for x in step1 if isinstance(x, (int, float))]

    # 3. Filter negative values
    step3 = [x for x in step2 if x >= 0]

    return step3

raw_data = [10, 20, None, 40, None, 60, "abc", -5, 70, 0]
cleaned_data = process_data_pipeline(raw_data)

print(f"\nRaw data: {raw_data}")
print(f"Cleaned data: {cleaned_data}")

if cleaned_data:
    print(f"Mean: {sum(cleaned_data) / len(cleaned_data):.2f}")
else:
    print("Tidak ada valid data")

# Mini Project 2: Student Grading System
def grade_student(nilai):
    """Return grade dan status kelulusan."""
    if nilai >= 90:
        grade = "A"
        status = "Lulus dengan pujian"
    elif nilai >= 80:
        grade = "B"
        status = "Lulus sangat baik"
    elif nilai >= 70:
        grade = "C"
        status = "Lulus"
    elif nilai >= 60:
        grade = "D"
        status = "Lulus bersyarat"
    else:
        grade = "E"
        status = "Tidak lulus"

    return grade, status

nilai_siswa = [95, 82, 75, 65, 45]
print("\nNilai Siswa:")
for i, nilai in enumerate(nilai_siswa, 1):
    grade, status = grade_student(nilai)
    print(f"  Siswa {i}: {nilai} -> Grade {grade} ({status})")

# Mini Project 3: Feature Engineering
def create_features(data):
    """Buat features tambahan dari data."""
    features = data.copy()

    # Feature 1: Age group
    age = features.get("age", 0)
    if age < 18:
        features["age_group"] = "minor"
    elif age < 30:
        features["age_group"] = "young_adult"
    elif age < 60:
        features["age_group"] = "adult"
    else:
        features["age_group"] = "senior"

    # Feature 2: Income level
    income = features.get("income", 0)
    if income < 3000000:
        features["income_level"] = "low"
    elif income < 7000000:
        features["income_level"] = "medium"
    else:
        features["income_level"] = "high"

    # Feature 3: Is adult
    features["is_adult"] = age >= 18

    return features

raw_features = {"age": 25, "income": 5000000, "name": "Dendi"}
final_features = create_features(raw_features)

print("\nRaw Features:")
for key, value in raw_features.items():
    print(f"  {key}: {value}")

print("\nFinal Features:")
for key, value in final_features.items():
    print(f"  {key}: {value}")

print("\n" + "=" * 50)
print("LATIHAN SELESAI!")
print("=" * 50)
print("\nTips:")
print("- Coba modifikasi nilai-nilai di atas")
print("- Tambahkan latihan sendiri")
print("- Cek dokumentasi Python untuk function lainnya")
print("- Jalankan per bagian untuk memahami")
