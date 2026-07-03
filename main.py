# # Hands-On Practice: Building and Testing Your First FastAPI Endpoints
# # Now it's time to put your knowledge into practice! This section will guide you through creating and testing basic API endpoints using FastAPI, covering GET requests with path and query parameters, and a POST request with a Pydantic model. We will also utilize FastAPI's interactive documentation to test our endpoints.

# from fastapi import FastAPI
# from typing import Optional

# app = FastAPI()

# # --- In-memory data store for books ---
# books_db = [
#     {"id": 1, "title": "The Hitchhiker's Guide to the Galaxy", "author": "Douglas Adams", "year": 1979},
#     {"id": 2, "title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813},
#     {"id": 3, "title": "1984", "author": "George Orwell", "year": 1949},
#     {"id": 4, "title": "The Lord of the Rings", "author": "J.R.R. Tolkien", "year": 1954},
#     {"id": 5, "title": "The Restaurant at the End of the Universe", "author": "Douglas Adams", "year": 1980}
# ]

# # --- GET Endpoint: Get all books (with optional author filter) ---
# @app.get('/books/')
# def get_all_books(
#     author: Optional[str] = None,  # Optional query parameter for author
#     limit: int = 10  # Optional query parameter for limit
# ):
#     """Retrieves a list of books. Can be filtered by author and limited."""
    
#     filtered_books = books_db
#     if author:
#         filtered_books = [book for book in books_db if book["author"].lower() == author.lower()]
        
#     # Apply limit, ensuring it does not exceed the number of available books
#     limited_books = filtered_books[:min(limit, len(filtered_books))]
    
#     return {
#         "total_available": len(books_db),
#         "total_filtered": len(filtered_books),
#         "books_returned": len(limited_books),
#         "data": limited_books
#     }

# # --- GET Endpoint: Get a specific book by ID (Path Parameter) ---
# @app.get('/books/{book_id}')
# def get_book_by_id(book_id: int):
#     """Retrieves a specific book using its unique ID."""
    
#     for book in books_db:
#         if book["id"] == book_id:
#             return book
            
#     # If book is not found, raise an HTTPException
#     from fastapi import HTTPException
#     raise HTTPException(status_code=404, detail=f"Book with ID {book_id} not found")

# # --- Root endpoint for basic check ---
# @app.get('/')
# def read_root():
#     return {"message": "Welcome to the Book API!"}


# # Get All Books (Default): Navigate to http://127.0.0.1:8000/books/. This will return the first 10 books (or fewer if there aren't 10).
# # Get All Books (Filtered by Author): Navigate to http://127.0.0.1:8000/books/?author=Douglas%20Adams. Note that spaces in the author's name are URL-encoded as %20. You should get books by Douglas Adams.
# # Get All Books (Filtered and Limited): Navigate to http://127.0.0.1:8000/books/?author=Douglas%20Adams&limit=1. This will return only the first book by Douglas Adams.
# # Get Specific Book by ID: Navigate to http://127.0.0.1:8000/books/3. You should get the details for "1984".
# # Get Specific Book (Not Found): Navigate to http://127.0.0.1:8000/books/99. You should receive a 404 error response with a JSON body like:


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# --- Pydantic Model for Book --- 
class Book(BaseModel):
    title: str
    author: str
    year: int
    # Optional fields can have default values or be Optional[Type]
    genre: Optional[str] = None 

# --- In-memory data store for books ---
books_db = [
    {"id": 1, "title": "The Hitchhiker's Guide to the Galaxy", "author": "Douglas Adams", "year": 1979},
    # ... (rest of your books_db data)
]

# Keep track of the next available ID
next_book_id = len(books_db) + 1

# --- GET Endpoints (as defined previously) ---
@app.get('/books/')
def get_all_books(
    author: Optional[str] = None,
    limit: int = 10
):
    """Retrieves a list of books. Can be filtered by author and limited."""
    filtered_books = books_db
    if author:
        filtered_books = [book for book in books_db if book["author"].lower() == author.lower()]
    limited_books = filtered_books[:min(limit, len(filtered_books))]
    return {
        "total_available": len(books_db),
        "total_filtered": len(filtered_books),
        "books_returned": len(limited_books),
        "data": limited_books
    }

@app.get('/books/{book_id}')
def get_book_by_id(book_id: int):
    """Retrieves a specific book using its unique ID."""
    for book in books_db:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail=f"Book with ID {book_id} not found")

# --- Root endpoint ---
@app.get('/')
def read_root():
    return {"message": "Welcome to the Book API!"}

# --- POST Endpoint: Add a new book ---
@app.post('/books/', response_model=Book) # response_model helps document the output structure
def add_new_book(book: Book):
    """Adds a new book to the collection."""
    global next_book_id
    
    # Create a dictionary from the Pydantic model, adding the ID
    new_book_data = book.dict()
    new_book_data["id"] = next_book_id
    
    # Add to our in-memory database
    books_db.append(new_book_data)
    
    # Increment the ID for the next book
    next_book_id += 1
    
    # Return the newly created book (FastAPI will serialize the Book model)
    # We need to return a Book model instance for response_model to work correctly
    return Book(**new_book_data)


# Practice Exercises:

# Extend the Book API: Add a PUT endpoint to update an existing book by its ID and a DELETE endpoint to remove a book. Remember to use Pydantic models for the PUT request body.
# Create a Simple User API: Build endpoints for managing users:
# POST /users/: Create a new user (requires name, email in request body).
# GET /users/: Get a list of all users (optional query parameter active_only=true/false).
# GET /users/{user_id}: Get a specific user by ID.
# DELETE /users/{user_id}: Delete a user.
# Explore Response Models: For the user API, define a UserResponse Pydantic model that only exposes the id, username, and email fields, and use it as the response_model for your GET endpoints.