# Hands-on Component 2: Implementing Custom Validation for Specific Fields

# This component focuses on using Field for precise validation rules. We will create a model for a `ProductReview` that includes several fields with specific constraints.

# Task:

# Define a ProductReview Pydantic model.
# Add a rating field (integer) that must be between 1 and 5 (inclusive). Use Field with ge and le.
# Add a comment field (string) that is optional but, if provided, must be at least 10 characters long and at most 500 characters. Use Field with min_length and max_length.
# Add a reviewer_name field (string) that is required and must be between 3 and 50 characters. Use Field with min_length and max_length.
# Add a product_sku field (string) that must match a specific pattern (e.g., 'PROD-' followed by 5 digits). Use Field with the pattern argument.
# Create a dictionary representing a valid review and instantiate the ProductReview model.
# Create a dictionary representing an invalid review (e.g., rating out of bounds, SKU mismatch) and attempt to instantiate the ProductReview model. Observe the validation error.
# This exercise will give you hands-on experience in applying detailed constraints to your model fields using Field.

from pydantic import BaseModel, Field, ValidationError
from typing import Optional

class ProductReview(BaseModel):
    # Rating: 1 to 5 (inclusive)
    rating: int = Field(..., ge=1, le=5)
    
    # Comment: Optional, 10 to 500 characters
    comment: Optional[str] = Field(None, min_length=10, max_length=500)
    
    # Reviewer Name: 3 to 50 characters
    reviewer_name: str = Field(..., min_length=3, max_length=50)
    
    # Product SKU: Must match 'PROD-' followed by 5 digits
    product_sku: str = Field(..., pattern=r'^PROD-\d{5}$')

# --- 1. Valid Review Instance ---
valid_data = {
    "rating": 5,
    "comment": "This product exceeded my expectations!",
    "reviewer_name": "Jane Doe",
    "product_sku": "PROD-12345"
}

try:
    review = ProductReview(**valid_data)
    print("Valid Review Created Successfully:")
    print(review.model_dump())
except ValidationError as e:
    print(e)

# --- 2. Invalid Review Instance ---
invalid_data = {
    "rating": 6,  # Invalid: Out of bounds
    "comment": "Too short",  # Invalid: Less than 10 characters
    "reviewer_name": "JD",  # Invalid: Less than 3 characters
    "product_sku": "ABC-123"  # Invalid: Pattern mismatch
}

print("\nAttempting to create an invalid review:")
try:
    ProductReview(**invalid_data)
except ValidationError as e:
    print(f"Validation Error caught: {e.json()}")