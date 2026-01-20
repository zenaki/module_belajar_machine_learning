# Template untuk Final Project
# Copy dan modify sesuai project yang dipilih

# ========================================
# PROJECT TEMPLATE
# ========================================

PROJECT_NAME = "Nama Project Anda"
PROJECT_TYPE = "classification"  # atau "regression", "multiclass"

# ========================================
# 1. IMPORT LIBRARIES
# ========================================
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, mean_squared_error, classification_report
import joblib
import warnings
warnings.filterwarnings('ignore')

# ========================================
# 2. LOAD DATA
# ========================================
def load_data(data_path):
    """
    Load data dari file
    """
    df = pd.read_csv(data_path)
    print("Data Shape:", df.shape)
    print("\nFirst 5 rows:")
    print(df.head())
    return df

# ========================================
# 3. EXPLORATORY DATA ANALYSIS
# ========================================
def explore_data(df):
    """
    EDA: Data exploration
    """
    print("\n=== Data Info ===")
    print(df.info())

    print("\n=== Missing Values ===")
    print(df.isnull().sum())

    print("\n=== Statistical Summary ===")
    print(df.describe())

    # Plot correlations
    if len(df.select_dtypes(include=[np.number]).columns) > 0:
        plt.figure(figsize=(12, 8))
        sns.heatmap(df.corr(), annot=True, cmap='coolwarm', center=0)
        plt.title('Correlation Matrix')
        plt.tight_layout()
        plt.savefig('correlation_matrix.png')
        plt.show()

# ========================================
# 4. DATA PREPROCESSING
# ========================================
def preprocess_data(df, target_column):
    """
    Preprocess data untuk ML
    """
    # Copy dataframe
    df_clean = df.copy()

    # Handle missing values
    df_clean = df_clean.fillna(df_clean.mean())

    # Encode categorical variables
    categorical_cols = df_clean.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        if col != target_column:
            le = LabelEncoder()
            df_clean[col] = le.fit_transform(df_clean[col])

    # Separate features and target
    X = df_clean.drop(columns=[target_column])
    y = df_clean[target_column]

    # Encode target if categorical
    if y.dtype == 'object':
        le_target = LabelEncoder()
        y = le_target.fit_transform(y)
        return X, y, le_target
    else:
        return X, y, None

# ========================================
# 5. FEATURE ENGINEERING
# ========================================
def engineer_features(X):
    """
    Feature engineering
    """
    # Add your custom features here
    # Example: X['feature_ratio'] = X['feature1'] / X['feature2']

    return X

# ========================================
# 6. TRAIN-TEST SPLIT
# ========================================
def split_data(X, y, test_size=0.2, random_state=42):
    """
    Split data menjadi train dan test
    """
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )

    print(f"\n=== Data Split ===")
    print(f"Training: {X_train.shape}")
    print(f"Testing: {X_test.shape}")

    return X_train, X_test, y_train, y_test

# ========================================
# 7. SCALE FEATURES
# ========================================
def scale_features(X_train, X_test):
    """
    Scale features menggunakan StandardScaler
    """
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    return X_train_scaled, X_test_scaled, scaler

# ========================================
# 8. TRAIN MODEL
# ========================================
def train_model(X_train, y_train, model_type='logistic'):
    """
    Train model
    """
    if model_type == 'logistic':
        from sklearn.linear_model import LogisticRegression
        model = LogisticRegression(random_state=42)
    elif model_type == 'decision_tree':
        from sklearn.tree import DecisionTreeClassifier
        model = DecisionTreeClassifier(random_state=42)
    elif model_type == 'random_forest':
        from sklearn.ensemble import RandomForestClassifier
        model = RandomForestClassifier(random_state=42)
    elif model_type == 'linear_regression':
        from sklearn.linear_model import LinearRegression
        model = LinearRegression()
    elif model_type == 'random_forest_regression':
        from sklearn.ensemble import RandomForestRegressor
        model = RandomForestRegressor(random_state=42)
    else:
        raise ValueError("Model type not supported")

    model.fit(X_train, y_train)
    return model

# ========================================
# 9. EVALUATE MODEL
# ========================================
def evaluate_model(model, X_test, y_test, is_classification=True):
    """
    Evaluate model performance
    """
    y_pred = model.predict(X_test)

    if is_classification:
        accuracy = accuracy_score(y_test, y_pred)
        print(f"\n=== Model Performance ===")
        print(f"Accuracy: {accuracy:.4f}")
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred))

        return accuracy
    else:
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        print(f"\n=== Model Performance ===")
        print(f"MSE: {mse:.2f}")
        print(f"RMSE: {rmse:.2f}")

        return rmse

# ========================================
# 10. SAVE MODEL
# ========================================
def save_model(model, filename='model.pkl'):
    """
    Save trained model
    """
    joblib.dump(model, filename)
    print(f"\nModel saved to {filename}")

# ========================================
# 11. MAIN PIPELINE
# ========================================
def main(data_path, target_column, model_type='logistic'):
    """
    Main ML pipeline
    """
    print(f"{'='*60}")
    print(f"Starting Project: {PROJECT_NAME}")
    print(f"{'='*60}\n")

    # 1. Load data
    df = load_data(data_path)

    # 2. Explore data
    explore_data(df)

    # 3. Preprocess
    X, y, label_encoder = preprocess_data(df, target_column)

    # 4. Feature engineering
    X = engineer_features(X)

    # 5. Split
    X_train, X_test, y_train, y_test = split_data(X, y)

    # 6. Scale
    X_train_scaled, X_test_scaled, scaler = scale_features(X_train, X_test)

    # 7. Train
    model = train_model(X_train_scaled, y_train, model_type)

    # 8. Evaluate
    evaluate_model(model, X_test_scaled, y_test, is_classification=(PROJECT_TYPE != 'regression'))

    # 9. Save
    save_model(model)

    return model, scaler, label_encoder

# ========================================
# 12. RUN
# ========================================
if __name__ == "__main__":
    # Modify ini sesuai project
    DATA_PATH = "path/to/your/dataset.csv"
    TARGET_COLUMN = "target"

    # Run pipeline
    model, scaler, label_encoder = main(DATA_PATH, TARGET_COLUMN)

    print("\n✅ Project selesai!")
    print("Next: Deploy model dengan FastAPI (Hari 15)")
