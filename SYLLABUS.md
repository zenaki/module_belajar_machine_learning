# Syllabus Belajar Machine Learning: Data Prediction & FastAPI Production

## Deskripsi Modul
Modul ini dirancang untuk pemula yang ingin belajar machine learning dengan fokus pada data prediction dan deployment menggunakan FastAPI. Tidak memerlukan pengalaman sebelumnya dalam machine learning.

## Target Audience
- Pemula yang baru mengenal Python
- Orang awam yang ingin belajar machine learning
- Developer yang ingin mengembangkan skill di bidang data science

## Learning Outcomes
Setelah menyelesaikan modul ini, peserta akan mampu:
1. Memahami konsep dasar machine learning untuk data prediction
2. Menggunakan Python dan library machine learning (scikit-learn)
3. Memproses data untuk training model
4. Membangun model prediction yang efektif
5. Deploy model menggunakan FastAPI untuk production

## Prerequisites
- Python 3.7 atau lebih tinggi
- Dasar pemrograman (opsional, akan dijelaskan dalam modul)
- Motivasi untuk belajar!

---

## 📚 Struktur Materi

### Modul 1: Python Fundamentals untuk Machine Learning (2 Hari)

#### Hari 1: Python Basics
- **Pengenalan Python**
  - Instalasi dan environment setup
  - Variabel dan tipe data
  - Operator dasar

- **Control Flow**
  - Conditional statements (if, else, elif)
  - Loops (for, while)
  - List comprehensions

- **Fungsi**
  - Membuat dan memanggil fungsi
  - Parameters dan return values
  - Lambda functions

- **Latihan**: Mini kalkulator dan data structure manipulations

#### Hari 2: Python untuk Data Science
- **Library Dasar**
  - NumPy: Operasi array dan matematika
  - Pandas: Manipulasi data tabular
  - Matplotlib: Visualisasi data

- **Hands-on**: Membaca dan mengeksplor dataset sederhana

---

### Modul 2: Data Preprocessing (2 Hari)

#### Hari 3: Memahami Data
- **Konsep Dataset**
  - Features (variabel input)
  - Target (variabel output)
  - Types of data: Numerical, Categorical, Ordinal

- **Eksplorasi Data (EDA)**
  - Statistik dasar (mean, median, mode)
  - Distribusi data
  - Missing values dan outliers

- **Hands-on**: Analisis dataset sample

#### Hari 4: Data Cleaning & Preparation
- **Handling Missing Values**
  - Menghapus missing values
  - Imputation (mean, median, mode)
  - Advanced imputation techniques

- **Feature Engineering**
  - Encoding categorical data (Label Encoding, One-Hot Encoding)
  - Feature scaling (Standardization, Normalization)
  - Feature selection

- **Train-Test Split**
  - Konsep train, validation, test sets
  - Stratified splitting

- **Hands-on**: Clean dan preprocess dataset untuk ML

---

### Modul 3: Machine Learning Fundamentals (3 Hari)

#### Hari 5: Konsep Machine Learning
- **Pengenalan ML**
  - Apa itu Machine Learning?
  - Types of ML: Supervised, Unsupervised, Reinforcement
  - Workflow ML: Data → Train → Evaluate → Deploy

- **Supervised Learning**
  - Classification vs Regression
  - Metrics evaluation:
    - Regression: MSE, RMSE, MAE, R²
    - Classification: Accuracy, Precision, Recall, F1-Score

- **Hands-on**: Understanding ML dengan contoh sederhana

#### Hari 6: Regression Models
- **Linear Regression**
  - Konsep dasar linear regression
  - Simple vs Multiple Linear Regression
  - Interpretasi koefisien

- **Decision Tree Regression**
  - Konsep decision tree untuk regression
  - Overfitting dan underfitting

- **Model Evaluation**
  - Cross-validation
  - Hyperparameter tuning basics

- **Hands-on**: Prediksi harga rumah/sales

#### Hari 7: Classification Models
- **Logistic Regression**
  - Konsep dasar dan sigmoid function
  - Binary classification

- **Decision Tree Classification**
  - Konsep decision tree untuk classification
  - Feature importance

- **Random Forest**
  - Ensemble learning
  - Bagging technique

- **Hands-on**: Prediksi customer churn/spam detection

---

### Modul 4: Advanced Prediction Models (2 Hari)

#### Hari 8: Model Selection & Optimization
- **Comparing Models**
  - Train multiple models
  - Compare performance metrics

- **Hyperparameter Tuning**
  - Grid Search
  - Random Search
  - Cross-validation dalam tuning

- **Model Persistence**
  - Save dan load model (joblib, pickle)
  - Version control untuk model

- **Hands-on**: Tuning dan memilih model terbaik

#### Hari 9: Real-world Case Study
- **Case Study: Sales Prediction**
  - Load dan explore real dataset
  - Data preprocessing
  - Build dan compare multiple models
  - Evaluate dan interpret hasil
  - Save final model

- **Hands-on**: Complete ML project end-to-end

---

### Modul 5: Deployment dengan FastAPI (3 Hari)

#### Hari 10: Introduction to FastAPI
- **Web API Basics**
  - Apa itu API?
  - RESTful API concepts
  - HTTP methods (GET, POST, PUT, DELETE)

- **FastAPI Fundamentals**
  - Instalasi dan setup
  - Membuat endpoint dasar
  - Request dan Response models
  - Pydantic untuk data validation

- **Hands-on**: Membuat API sederhana

#### Hari 11: Deploy ML Model dengan FastAPI
- **ML Model API**
  - Load trained model
  - Create prediction endpoint
  - Input validation dengan Pydantic
  - Error handling

- **API Best Practices**
  - Structuring project code
  - Documentation (Swagger UI)
  - Logging dan monitoring

- **Hands-on**: API untuk prediction model

#### Hari 12: Production Deployment
- **Preparation for Production**
  - Environment variables
  - Docker containerization (opsional)
  - Security considerations

- **Testing API**
  - Unit testing untuk API
  - Integration testing
  - Load testing basics

- **Deployment Options**
  - Cloud deployment (Render, Railway, AWS, dll)
  - CI/CD basics

- **Hands-on**: Deploy API ke cloud

---

### Modul 6: Project Akhir (3 Hari)

#### Hari 13: Project Planning
- Pilih topik project:
  1. House Price Prediction
  2. Customer Churn Prediction
  3. Sales Forecasting
  4. Loan Default Prediction
  5. Personal project idea

- Define problem statement
- Collect dan explore data

#### Hari 14: Development
- Data preprocessing
- Model training dan tuning
- Model evaluation
- Build FastAPI

#### Hari 15: Deployment & Presentation
- Deploy ke production
- Testing dan debugging
- Final presentation
- Code review dan feedback

---

## 📖 Resource dan Referensi

### Library yang akan digunakan:
- **Python**: 3.7+
- **NumPy**: Numerical computing
- **Pandas**: Data manipulation
- **Scikit-learn**: Machine learning algorithms
- **FastAPI**: Web framework
- **Uvicorn**: ASGI server
- **Pydantic**: Data validation
- **Joblib**: Model serialization

### Dokumentasi:
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

### Dataset untuk latihan:
- House Prices (California Housing)
- Iris Dataset
- Breast Cancer Dataset
- Customer Churn Dataset
- Sales Dataset

---

## 🎯 Assessment dan Project

### Quizzes (Setiap modul)
- Kuis pilihan ganda untuk menguji pemahaman konsep
- Latihan coding pendek

### Hands-on Exercises
- Latihan praktis di setiap materi
- Incremental difficulty

### Capstone Project
- Build complete ML pipeline
- Deploy dengan FastAPI
- Present hasil dan learning outcomes

---

## 📅 Timeline Suggested: 15 Hari (3 Minggu)

### Minggu 1: Fundamentals
- Hari 1-2: Python Basics
- Hari 3-4: Data Preprocessing
- Hari 5: ML Fundamentals

### Minggu 2: Model Building
- Hari 6-7: ML Models (Regression & Classification)
- Hari 8-9: Advanced & Case Study
- Hari 10: FastAPI Basics

### Minggu 3: Deployment & Project
- Hari 11: ML Model Deployment
- Hari 12: Production Deployment
- Hari 13-15: Final Project

---

## 💡 Tips untuk Pembelajaran:

1. **Practice makes perfect**: Coding setiap hari minimal 1-2 jam
2. **Understand before implement**: Jangan hanya copy-paste, pahami konsepnya
3. **Experiment**: Coba berbagai model dan parameter
4. **Ask questions**: Jangan ragu bertanya jika bingung
5. **Build something**: Terapkan konsep di project nyata
6. **Read documentation**: Biasakan membaca dokumentasi resmi

---

## 🚀 Setelah Menyelesaikan Modul:

1. **Advanced Topics**:
   - Deep Learning basics
   - Time series forecasting
   - NLP basics
   - Computer Vision basics

2. **Production Engineering**:
   - Kubernetes deployment
   - CI/CD pipelines
   - Monitoring dan logging
   - MLOps practices

3. **Specialized Domains**:
   - Financial ML
   - Healthcare ML
   - Marketing analytics
   - Recommendation systems

---

**Selamat belajar! 🎉**

*Machine learning adalah perjalanan, bukan tujuan. Nikmati prosesnya dan terus belajar!*
