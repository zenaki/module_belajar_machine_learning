# Latihan Hari 3: Memahami Data
import pandas as pd
import numpy as np

# Buat sample dataset
data = {
    'age': [25, 30, None, 35, 28],
    'income': [5000000, 8000000, 6000000, None, 7500000],
    'education': ['S1', 'S2', 'S1', 'S1', 'S3'],
    'city': ['JKT', 'BDG', 'JKT', 'SBY', 'JKT'],
    'purchased': [1, 0, 1, None, 1]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)
print("\nData Info:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nStatistik Deskriptif:")
print(df.describe())
