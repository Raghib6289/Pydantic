# BaseModel and FastAPI Integration:

# When you use a Pydantic model as a type hint for a parameter in a FastAPI path operation function (e.g., for the request body), FastAPI automatically uses model_validate() (or parse_obj()) to validate the incoming request data against your model. Similarly, when you specify a response model, FastAPI uses model_dump_json() (or json()) to serialize the returned data.

# Hands-On Component 3: Integrate Pydantic Models into FastAPI Path Operations (Conceptual)

# While we will not write a full FastAPI app here, let's conceptualize how our models would be used. Imagine you have a FastAPI application:

from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

# Assume Product and User models are defined as above

app = FastAPI()

# --- Product Model (as defined previously) ---
class Product(BaseModel):
    name: str
    price: float
    quantity: int
    description: Optional[str] = None
    sku: Optional[str] = None

# --- User Model (as defined previously) ---
class User(BaseModel):
    user_id: int
    username: str
    email: str
    is_active: bool = True
    tags: List[str]
    phone_number: Optional[str] = None
    role: str = 'viewer'

@app.post('/products/')
async def create_product(product: Product):
    # 'product' here is already a validated Pydantic model instance
    # You can access its fields directly: product.name, product.price, etc.
    print(f"Received product: {product.name}")
    # In a real app, you'd save this to a database
    return {"message": "Product created successfully", "product_data": None}

@app.post('/users/')
async def create_user(user: User):
    # 'user' is a validated Pydantic User model instance
    print(f"Received user: {user.username}")
    # Save user to database
    return {"message": "User created successfully", "user_data": None}

@app.get('/products/{product_id}', response_model=Product)
async def get_product(product_id: int):
    # In a real app, you'd fetch product data from a database
    # For demonstration, we return a dummy product
    return Product(name="Sample Product", price=10.0, quantity=5, sku=f"SKU-{product_id}")

# To run this (requires uvicorn):
# 1. Save the code as main.py
# 2. Run: uvicorn main:app --reload
# Then access http://127.0.0.1:8000/docs for interactive API documentation