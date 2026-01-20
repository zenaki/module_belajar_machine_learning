# API Concepts for ML Deployment

## 1. What is an API?

API (Application Programming Interface) adalah set aturan yang memungkinkan aplikasi berkomunikasi satu sama lain.

---

## 2. RESTful API

### REST Principles:

1. **Client-Server Architecture**: Client dan server terpisah
2. **Stateless**: Setiap request independent
3. **Cacheable**: Response bisa di-cache
4. **Layered System**: Bisa ada layers di antara client dan server

### HTTP Methods:

| Method | Purpose | Example |
|--------|---------|---------|
| GET | Retrieve data | `GET /predict` |
| POST | Create data | `POST /predict` |
| PUT | Update data | `PUT /model/{id}` |
| DELETE | Delete data | `DELETE /model/{id}` |

---

## 3. Request-Response Cycle

```
Client → Request → API → Process → Response → Client
```

### Request Components:
- **URL/Endpoint**: `http://api.example.com/predict`
- **Method**: POST
- **Headers**: Content-Type, Authorization
- **Body**: JSON data

### Response Components:
- **Status Code**: 200, 400, 500, dll
- **Headers**: Content-Type, dll
- **Body**: JSON data

---

## 4. HTTP Status Codes

### Success (2xx):
- **200 OK**: Request successful
- **201 Created**: Resource created
- **204 No Content**: Success but no content

### Client Error (4xx):
- **400 Bad Request**: Invalid request
- **401 Unauthorized**: Need authentication
- **403 Forbidden**: No permission
- **404 Not Found**: Resource not found
- **422 Unprocessable Entity**: Invalid data

### Server Error (5xx):
- **500 Internal Server Error**: Server error
- **502 Bad Gateway**: Invalid response from upstream

---

## 5. JSON (JavaScript Object Notation)

Format data umum untuk API.

### Example JSON:

```json
{
  "name": "Dendi",
  "age": 25,
  "features": {
    "age": 25,
    "income": 5000000
  },
  "predictions": [0.2, 0.8]
}
```

### Python ↔ JSON:

```python
import json

# Python → JSON
data = {"name": "Dendi", "age": 25}
json_str = json.dumps(data)

# JSON → Python
data = json.loads(json_str)
```

---

## 6. ML API Endpoint Examples

### Simple Prediction Endpoint:

```python
POST /predict
Content-Type: application/json

{
  "features": [25, 5000000, 1]
}

Response 200 OK:
{
  "prediction": 1,
  "probability": 0.85
}
```

### Batch Prediction Endpoint:

```python
POST /predict_batch
Content-Type: application/json

{
  "data": [
    {"features": [25, 5000000, 1]},
    {"features": [30, 7000000, 2]},
    {"features": [35, 9000000, 2]}
  ]
}

Response 200 OK:
{
  "predictions": [1, 1, 0],
  "probabilities": [0.85, 0.72, 0.35]
}
```

### Model Info Endpoint:

```python
GET /model/info

Response 200 OK:
{
  "model_name": "customer_churn_predictor",
  "version": "1.0.0",
  "trained_at": "2024-01-15",
  "accuracy": 0.92
}
```

---

## 7. API Security

### Authentication vs Authorization:

- **Authentication**: Verify siapa user
- **Authorization**: Verify apa yang boleh diakses

### Common Security Methods:

1. **API Keys**: Simple key-based auth
2. **JWT (JSON Web Tokens)**: Token-based auth
3. **OAuth 2.0**: Industry standard for authorization
4. **HTTPS**: Encrypt all traffic

### Example API Key:

```python
# Request
GET /predict
Authorization: Bearer your-secret-api-key
```

---

## 8. API Testing Tools

### 1. curl (Command Line)

```bash
# Simple GET
curl http://localhost:8000/

# POST with JSON
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [25, 5000000, 1]}'
```

### 2. Python requests

```python
import requests

# GET
response = requests.get('http://localhost:8000/')

# POST
data = {"features": [25, 5000000, 1]}
response = requests.post(
    'http://localhost:8000/predict',
    json=data
)
```

### 3. Postman / Insomnia
- GUI-based API testing
- Save requests
- Run tests

### 4. Swagger UI
- Interactive API documentation
- Test endpoints directly
- Auto-generated from FastAPI

---

## 9. API Best Practices

### Versioning:
```
/v1/predict
/v2/predict
```

### Consistent Naming:
```
✅ Good: /predict, /model/info
❌ Bad: /prediction, /get_model_info
```

### Proper Error Handling:
```json
{
  "error": "Invalid input",
  "details": "features must have 3 elements",
  "status_code": 400
}
```

### Rate Limiting:
- Limit requests per minute
- Prevent abuse

### Logging:
- Log requests
- Log errors
- Monitor performance

---

## 10. ML API Architecture

```
┌─────────────┐
│   Client    │
└──────┬──────┘
       │ HTTP Request
       ↓
┌─────────────┐     ┌──────────────┐
│   FastAPI   │────▶│ ML Model     │
│   Endpoint  │     │ (scikit-learn│
│             │     │  / pytorch)  │
└──────┬──────┘     └──────────────┘
       │
       │ HTTP Response
       ↓
┌─────────────┐
│   Client    │
└─────────────┘
```

---

## 11. Example: Simple ML API Design

### Input:
```json
{
  "age": 25,
  "income": 5000000,
  "education_level": "S1"
}
```

### Processing:
```python
# 1. Validate input
# 2. Preprocess (encode categorical)
# 3. Load model
# 4. Predict
# 5. Return result
```

### Output:
```json
{
  "prediction": 1,
  "probability": 0.85,
  "status": "success"
}
```

---

## Latihan

### Quiz:
1. Apa perbedaan antara GET dan POST method?
2. Apa status code untuk successful request?
3. Kenapa kita perlu API untuk ML deployment?
4. Apa itu JSON dan kenapa digunakan di API?

### Mini Task:
Buat design API endpoint untuk:
1. Predict house price
2. Get model information
3. Health check endpoint

Tentukan:
- HTTP method
- URL endpoint
- Request body structure
- Response format

---

## Summary

| Concept | Description |
|---------|-------------|
| **API** | Interface untuk komunikasi aplikasi |
| **REST** | Architecture style untuk API |
| **GET** | Retrieve data |
| **POST** | Create/send data |
| **JSON** | Format data untuk API |
| **Status Code** | Indikator request success/failure |
| **Authentication** | Verify user identity |
| **JWT** | Token-based authentication |

Next: FastAPI Fundamentals → `02_fastapi_fundamentals.md`
