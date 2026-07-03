# What are Data Parsing and Serialization?

# Parsing (or Loading): The process of taking raw data (typically strings, dictionaries, or lists) and converting it into a structured, type-safe Python object, such as a Pydantic model instance. Pydantic does this automatically when you instantiate a model with data.

# Serialization (or Dumping): The process of taking a Pydantic model instance and converting it back into a standard Python data structure (like a dictionary or list) or a specific format like JSON. This is essential when sending data back as an API response or saving it to a file.

# Why are Parsing and Serialization Important?

# Data Interoperability: Enables seamless data exchange between your Python application and other systems (APIs, databases, frontends).
# Type Safety: Parsing ensures that incoming data conforms to your defined types, preventing runtime errors. Serialization ensures outgoing data is in a predictable format.
# Data Transformation: Allows for cleaning, formatting, and restructuring of data during the conversion process.
# API Responses: Crucial for constructing well-formed JSON responses in web frameworks like FastAPI.
# Data Storage: Facilitates saving complex Python objects to formats like JSON or databases.
# Parsing Data with Pydantic

# As we've seen, Pydantic's primary strength is its automatic parsing. When you create an instance of a Pydantic model, it attempts to convert the input data to match the model's field types and structures.

# 1. From Dictionaries:

# This is the most common form of parsing.

from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str

user_data = {'id': 1, 'name': 'Alice'}
user = User(**user_data) # Pydantic parses the dictionary
print(user)
# 2. From JSON Strings:

# You can use the parse_raw method to parse a JSON string directly.

import json

class Product(BaseModel):
    product_id: str
    price: float

json_string = '{"product_id": "XYZ789", "price": 19.99}'
product = Product.model_validate_json(json_string)
print(product)
# 3. From Files:

# You can read data from a file (e.g., a JSON file) and then parse it.

# Assume 'data.json' contains: {"id": 10, "name": "Bob"}

# with open('data.json', 'r') as f:
#     data = json.load(f)
# user = User(**data)
# print(user)
# 4. Parsing Lists:

# Pydantic can parse lists of models.

from typing import List

class Item(BaseModel):
    name: str
    quantity: int

items_data = [
    {'name': 'Apple', 'quantity': 5},
    {'name': 'Banana', 'quantity': 10}
]

items = List[Item](items_data) # Pydantic parses the list
print(items)