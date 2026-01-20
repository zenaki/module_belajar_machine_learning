# ML Model API Endpoint

## 1. Simple Prediction Endpoint

```python
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

# Load trained model
model = joblib.load('trained_model.pkl')

# Define request model
class PredictionRequest(BaseModel):
    features: list[float]

@app.post("/predict")
def predict(request: PredictionRequest):
    """
    Predict using trained ML model
    """
    # Convert to numpy array
    features_array = np.array(request.features).reshape(1, -1)

    # Make prediction
    prediction = model.predict(features_array)[0]

    # Get probability if available
    if hasattr(model, 'predict_proba'):
        probability = model.predict_proba(features_array)[0].max()
    else:
        probability = None

    return {
        "prediction": int(prediction),
        "probability": float(probability) if probability is not None else None
    }
```

## 2. Model Info Endpoint

```python
@app.get("/model/info")
def model_info():
    """
    Get model information
    """
    return {
        "model_name": "customer_churn_predictor",
        "version": "1.0.0",
        "type": "RandomForestClassifier",
        "features": [
            "age",
            "income",
            "education_level",
            "city"
        ],
        "trained_at": "2024-01-15",
        "accuracy": 0.92,
        "status": "production"
    }
```

## 3. Batch Prediction Endpoint

```python
class BatchPredictionRequest(BaseModel):
    data: list[list[float]]  # List of feature arrays

@app.post("/predict/batch")
def predict_batch(request: BatchPredictionRequest):
    """
    Batch prediction for multiple data points
    """
    features_array = np.array(request.data)

    # Make predictions
    predictions = model.predict(features_array)

    # Get probabilities
    if hasattr(model, 'predict_proba'):
        probabilities = model.predict_proba(features_array).max(axis=1)
    else:
        probabilities = [None] * len(predictions)

    # Format results
    results = [
        {
            "index": i,
            "prediction": int(pred),
            "probability": float(prob) if prob is not None else None
        }
        for i, (pred, prob) in enumerate(zip(predictions, probabilities))
    ]

    return {
        "predictions": results,
        "total": len(results),
        "status": "success"
    }
```

## 4. Health Check Endpoint

```python
@app.get("/health")
def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "timestamp": str(pd.Timestamp.now())
    }
```

## 5. Complete ML API Example

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, validator
import joblib
import numpy as np
import pandas as pd
from typing import List, Optional

app = FastAPI(title="ML Model API", version="1.0.0")

# Load model
model = joblib.load('model.pkl')

class Features(BaseModel):
    age: int = Field(..., ge=0, le=120, description="Age in years")
    income: float = Field(..., ge=0, description="Annual income")
    education_level: str = Field(..., description="Education level")
    city: str = Field(..., description="City")

    @validator('education_level')
    def education_must_be_valid(cls, v):
        valid_levels = ['SD', 'SMP', 'SMA', 'S1', 'S2', 'S3']
        if v not in valid_levels:
            raise ValueError(f"Education level must be one of {valid_levels}")
        return v

@app.post("/predict")
def predict(features: Features):
    """
    Predict customer churn
    """
    try:
        # Preprocess
        # Convert categorical to numerical (simplified)
        education_mapping = {'SD': 1, 'SMP': 2, 'SMA': 3, 'S1': 4, 'S2': 5, 'S3': 6}
        city_mapping = {'JKT': 1, 'BDG': 2, 'SBY': 3}

        feature_array = np.array([
            features.age,
            features.income,
            education_mapping.get(features.education_level, 0),
            city_mapping.get(features.city, 0)
        ]).reshape(1, -1)

        # Predict
        prediction = model.predict(feature_array)[0]
        probability = model.predict_proba(feature_array)[0].max()

        return {
            "prediction": int(prediction),
            "probability": float(probability),
            "prediction_label": "Churn" if prediction == 1 else "Stay",
            "confidence": "High" if probability > 0.8 else "Low"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

## Usage Examples:

### Using curl:

```bash
# Simple prediction
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "age": 25,
    "income": 5000000,
    "education_level": "S1",
    "city": "JKT"
  }'

# Model info
curl http://localhost:8000/model/info

# Health check
curl http://localhost:8000/health
```

### Using Python requests:

```python
import requests

url = "http://localhost:8000/predict"
data = {
    "age": 25,
    "income": 5000000,
    "education_level": "S1",
    "city": "JKT"
}

response = requests.post(url, json=data)
print(response.json())
```

### Using Swagger UI:
Open http://localhost:8000/docs in browser
