# Python Introduction untuk Machine Learning

## Apa itu Python?

Python adalah bahasa pemrograman tingkat tinggi yang:
- **Mudah dipelajari**: Syntax yang sederhana dan mudah dibaca
- **Powerful**: Mendukung berbagai paradigma pemrograman
- **Populer di Data Science**: Banyak library untuk ML dan data analysis
- **Open Source**: Gratis untuk digunakan dan dikembangkan

## Mengapa Python untuk Machine Learning?

1. **Library Lengkap**: NumPy, Pandas, Scikit-learn, TensorFlow, PyTorch
2. **Komunitas Besar**: Banyak dokumentasi dan support
3. **Flexible**: Dapat digunakan untuk research hingga production
4. **Cross-platform**: Berjalan di Windows, macOS, Linux

## Instalasi Python

### Cek Python yang Terinstall

Buka terminal/command prompt dan ketik:

```bash
python3 --version
# atau
python --version
```

### Jika Belum Terinstall

Download Python dari [python.org](https://www.python.org/downloads/)

Atau gunakan package manager:

**macOS (dengan Homebrew):**
```bash
brew install python
```

**Windows:**
- Download installer dari python.org
- Centang "Add Python to PATH" saat instalasi

### Setup Virtual Environment

Virtual environment sangat penting untuk mengisolasi dependencies project.

**Membuat virtual environment:**
```bash
python3 -m venv venv
```

**Aktivasi:**
- macOS/Linux: `source venv/bin/activate`
- Windows: `venv\Scripts\activate`

**Deaktivasi:**
```bash
deactivate
```

## Install Library Machine Learning

Setelah virtual environment aktif, install library yang diperlukan:

```bash
pip install numpy pandas scikit-learn matplotlib seaborn fastapi uvicorn pydantic
```

## Python Interpreter vs Script

### 1. Interactive Interpreter (REPL)

Cobalah di terminal:

```python
python3
>>> print("Hello, Machine Learning!")
Hello, Machine Learning!
>>> 2 + 2
4
>>> exit()
```

### 2. Python Script (.py file)

Buat file `hello.py`:
```python
print("Hello, Machine Learning!")
```

Jalankan:
```bash
python3 hello.py
```

### 3. Jupyter Notebook (Recommended untuk ML)

Install Jupyter:
```bash
pip install jupyter
```

Jalankan:
```bash
jupyter notebook
```

## Basic Python Syntax

### Hello World

```python
print("Hello, Machine Learning!")
```

### Comments

```python
# Ini adalah single-line comment

"""
Ini adalah multi-line comment
berguna untuk dokumentasi
"""
```

### Variables

```python
nama = "Dendi"
umur = 25
tinggi_badan = 1.75
is_active = True

print(nama)        # Dendi
print(umur)        # 25
```

### Data Types

```python
# Integer
x = 10

# Float
y = 3.14

# String
z = "Machine Learning"

# Boolean
w = True

# List (akan dibahas lebih detail)
a = [1, 2, 3]

# Dictionary (akan dibahas lebih detail)
b = {"nama": "Dendi", "umur": 25}
```

## Indentation di Python

Python menggunakan indentation (spasi/tab) untuk mendefinisikan blok code:

```python
if umur > 18:
    print("Dewasa")
    print("Boleh mengemudi")
else:
    print("Anak-anak")
    print("Tidak boleh mengemudi")
```

⚠️ **Penting**: Konsisten menggunakan 4 spasi (standard Python), bukan tab!

## Latihan Pemahaman

### Pertanyaan:
1. Apa bedanya `python` dan `python3` di command line?
2. Mengapa kita perlu virtual environment?
3. Apa yang terjadi jika indentation tidak konsisten?

### Mini Task:
1. Buat virtual environment baru bernama `ml_env`
2. Aktivasi dan install library `numpy`
3. Buat script Python yang:
   - Mendefinisikan variable nama, umur, kota
   - Print semua variable tersebut
   - Cek tipe data setiap variable dengan `type()` function

## Checklist Hari Ini:

- [ ] Python terinstall
- [ ] Virtual environment dibuat
- [ ] Library dasar terinstall (numpy, pandas, matplotlib)
- [ ] Mengerti cara menjalankan Python script
- [ ] Mengerti indentation di Python

## Next: Variables dan Data Types

Lanjut ke materi berikutnya: `02_variables_data_types.md`
