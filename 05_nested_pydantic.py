from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    id: int
    name: str
    email: str
    address: Address  # This field is an instance of the Address model

# Example usage:
user_data = {
    'id': 1,
    'name': 'Alice Smith',
    'email': 'alice.smith@example.com',
    'address': {
        'street': '123 Main St',
        'city': 'Anytown',
        'zip_code': '12345'
    }
}

user = User(**user_data)

print(user)
print(user.address.city)

# Real-World Scenario: E-commerce Product Catalog

# Imagine building an API for an e-commerce product catalog. Each product might have:

# Basic details (name, description, price).
# A list of images, where each image has a URL and an alt text.
# Specifications, which could be a dictionary of key-value pairs (e.g., {'color': 'blue', 'size': 'M'}).
# A manufacturer object with its own details (name, country).
# This can be elegantly modeled using nested Pydantic models:

# from typing import List, Dict

# class Image(BaseModel):
#     url: str
#     alt_text: str

# class Manufacturer(BaseModel):
#     name: str
#     country: str

# class Product(BaseModel):
#     product_id: str
#     name: str
#     description: str
#     price: float
#     images: List[Image]
#     specifications: Dict[str, str]
#     manufacturer: Manufacturer
# This structure provides a clear, type-safe, and validated representation of complex product data, making it easy to work with in your FastAPI application.