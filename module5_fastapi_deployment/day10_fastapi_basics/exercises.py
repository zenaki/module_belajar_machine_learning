# Latihan Hari 10: FastAPI Basics

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="FastAPI Learning", version="1.0.0")

# Latihan 1: Basic Endpoints
# ========================================
@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI!"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}


# Latihan 2: Pydantic Models untuk Validation
# ========================================
class User(BaseModel):
    name: str
    age: int
    email: str

@app.post("/users")
def create_user(user: User):
    return {
        "message": "User created",
        "user": {
            "name": user.name,
            "age": user.age,
            "email": user.email
        }
    }


# Latihan 3: Query Parameters
# ========================================
@app.get("/search")
def search_items(keyword: str, limit: int = 10, skip: int = 0):
    return {
        "keyword": keyword,
        "limit": limit,
        "skip": skip,
        "message": f"Searching for '{keyword}' with limit={limit}, skip={skip}"
    }


# Latihan 4: Path Parameters
# ========================================
@app.get("/users/{user_id}")
def get_user(user_id: int, details: bool = False):
    user_data = {"id": user_id, "name": f"User {user_id}"}

    if details:
        user_data.update({
            "email": f"user{user_id}@example.com",
            "age": 25 + user_id
        })

    return user_data


# Latihan 5: Request Body
# ========================================
class PredictionRequest(BaseModel):
    features: list[float]
    model_version: Optional[str] = "v1.0"

@app.post("/predict")
def predict(request: PredictionRequest):
    # Simulasi prediction
    prediction = sum(request.features) / len(request.features)

    return {
        "prediction": prediction,
        "model_version": request.model_version,
        "status": "success"
    }


# Latihan 6: Error Handling
# ========================================
@app.get("/divide/{a}/{b}")
def divide(a: float, b: float):
    if b == 0:
        return {"error": "Cannot divide by zero", "status": "error"}
    return {"result": a / b, "status": "success"}


# Latihan 7: Complex Data Structures
# ========================================
class Address(BaseModel):
    street: str
    city: str
    country: str

class Person(BaseModel):
    name: str
    age: int
    address: Address

@app.post("/persons")
def create_person(person: Person):
    return {
        "message": "Person created",
        "name": person.name,
        "city": person.address.city,
        "country": person.address.country
    }


# Latihan 8: List Operations
# ========================================
@app.get("/items")
def get_items(limit: int = 10, sort_by: Optional[str] = None):
    items = [
        {"id": 1, "name": "Item 1", "price": 100},
        {"id": 2, "name": "Item 2", "price": 200},
        {"id": 3, "name": "Item 3", "price": 150},
    ]

    # Sort jika diminta
    if sort_by:
        items.sort(key=lambda x: x.get(sort_by, 0))

    # Limit results
    return items[:limit]


if __name__ == "__main__":
    import uvicorn
    print("Starting FastAPI server...")
    print("Open http://localhost:8000/docs for interactive API docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
