# Hands-on Component 3: Parsing and Serializing Data using Pydantic

# This component will solidify your understanding of how Pydantic handles data conversion.

# Task:

# Define a Pydantic model named Book with fields: title (str), author_name (str), publication_year (int), and isbn (str, optional).
# Create a JSON string representing a book.
# Use Pydantic's parse_raw method to parse this JSON string into a Book model instance. Print the resulting model.
# Create another JSON string for a book, but this time omit the optional isbn field. Parse it and print the model.
# Create a Book model instance with some data.
# Use the .model_dump() method to convert this instance into a dictionary. Print the dictionary.
# Use the .model_dump_json() method to convert the instance into a JSON string. Print the JSON string.
# Use .model_dump_json(indent=2) to print a pretty-formatted JSON string.
# Create a Book instance and serialize it to JSON, but exclude the publication_year field. Print the result.
# This exercise will provide practical experience in both taking external data and converting your Pydantic models back into usable formats.

from pydantic import BaseModel, Field
from typing import Optional
import json

# 1. Define the Pydantic model
class Book(BaseModel):
    title: str
    author_name: str
    publication_year: int
    isbn: Optional[str] = None

# 2. Parsing JSON strings
json_data_full = '{"title": "The Great Gatsby", "author_name": "F. Scott Fitzgerald", "publication_year": 1925, "isbn": "978-0743273565"}'
json_data_no_isbn = '{"title": "1984", "author_name": "George Orwell", "publication_year": 1949}'

book1 = Book.model_validate_json(json_data_full)
book2 = Book.model_validate_json(json_data_no_isbn)

print(f"Parsed Book 1: {book1}")
print(f"Parsed Book 2: {book2}\n")

# 3. Serializing/Dumping data
my_book = Book(title="Dune", author_name="Frank Herbert", publication_year=1965, isbn="978-0441172719")

# Convert to dictionary
book_dict = my_book.model_dump()
print(f"As Dictionary: {book_dict}")

# Convert to JSON string
book_json = my_book.model_dump_json()
print(f"As JSON: {book_json}")

# Convert to pretty-formatted JSON
pretty_json = my_book.model_dump_json(indent=2)
print(f"Pretty JSON:\n{pretty_json}")

# 4. Serialize with exclusion
# Exclude publication_year
excluded_json = my_book.model_dump_json(exclude={'publication_year'})
print(f"\nJSON excluding publication_year: {excluded_json}")
