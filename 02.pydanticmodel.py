# Part 2: Defining a Pydantic Model for POST Requests

# Now, let's add functionality to add new books to our collection. This requires a POST request with a request body.

# First, we need to define a Pydantic model for the book data we expect to receive. Add the following code to your main.py file, above the existing endpoints:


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