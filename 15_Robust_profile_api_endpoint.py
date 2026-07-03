# Practical Application: Building a Robust User Profile API Endpoint
# Now, let's integrate the advanced Pydantic features we've learned into a practical application. We will build a FastAPI endpoint that handles user profile creation, incorporating nested models, field constraints, custom validation, and proper serialization.

# Scenario:

# We are building a user management system. We need an API endpoint to create a new user profile. The user profile should include:

# A unique user ID (UUID).

# Basic personal information (username, email).

# An address (street, city, zip code).

# A list of phone numbers (type and number).

# Registration date (datetime).

# A password (with strength requirements).

# We will use Pydantic to define the data structures and enforce validation rules.

# Step 1: Define Pydantic Models
# We'll start by defining the necessary Pydantic models, leveraging nested structures and Field for constraints.


from fastapi import HTTPException, FastAPI
from pydantic import BaseModel, Field, field_validator, EmailStr, ConfigDict
from typing import List, Optional
from datetime import datetime
from uuid import uuid4, UUID

# Nested Model: Address
class Address(BaseModel):
    street: str
    city: str
    zip_code: str = Field(..., min_length=5, max_length=10)

# Nested Model: PhoneNumber
class PhoneNumber(BaseModel):
    type: str = Field(..., pattern=r'^(home|work|mobile)$') # Allowed types: null, work, mobile
    number: str = Field(..., pattern=r'^\d{3}-\d{3}-\d{4}$') # Example format: XXX-XXX-XXXX

# Main Model: UserProfile
class UserProfile(BaseModel):
    user_id: UUID = Field(default_factory=uuid4)
    username: str = Field(..., min_length=3, max_length=50, pattern=r'^[a-zA-Z0-9_]+$')
    email: EmailStr
    address: Address
    phone_numbers: List[PhoneNumber] = Field(default_factory=list)
    registration_date: datetime = Field(default_factory=lambda: datetime.now(datetime.timezone.utc))
    password: str

    # Custom Validators
    @field_validator('password')
    def password_must_be_strong(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if not any(c.islower() for c in v):
            raise ValueError('Password must contain at least one lowercase letter')
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not any(c.isdigit() for c in v):
            raise ValueError('Password must contain at least one digit')
        return v

    @field_validator('registration_date')
    def registration_date_cannot_be_in_future(cls, v):
        if v > datetime.now(datetime.timezone.utc):
            raise ValueError('Registration date cannot be in the future')
        return v

    # Configuration for handling extra fields (optional, but good practice)
    class ConfigDict:
    #     extra = 'forbid' # Disallow any fields not defined in the model
        # For Pydantic v2+ use:
        model_config = ConfigDict(extra='forbid')


# --- FastAPI Application ---

app = FastAPI()

# In-memory storage for user profiles (for demonstration purposes)
# In a real application, you would use a database.
users_db = {}

@app.post('/users/', response_model=UserProfile, status_code=201)
def create_user(user_profile: UserProfile):
    """
    Creates a new user profile.

    Pydantic automatically validates the request body against the UserProfile model.
    If validation fails, FastAPI returns a 422 Unprocessable Entity error.
    """
    # Check if username or email already exists (basic check)
    for existing_user in users_db.values():
        if existing_user.username == user_profile.username:
            raise HTTPException(status_code=400, detail='Username already exists')
        if existing_user.email == user_profile.email:
            raise HTTPException(status_code=400, detail='Email already exists')

    # Store the user profile
    users_db[str(user_profile.user_id)] = user_profile

    # Return the created user profile
    return user_profile

@app.get('/users/{user_id}', response_model=UserProfile)
def get_user(user_id: str):
    """
    Retrieves a user profile by its ID.
    """
    user = users_db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user

# Example of how to run the app:
# uvicorn main:app --reload

# Testing and Verification: Sending Valid and Invalid Data
# To ensure our Pydantic models and FastAPI endpoint are working correctly, we need to test them with both valid and invalid data.

# How to Test:

# You can test your FastAPI application using:

# FastAPI's built-in interactive documentation (Swagger UI) at /docs

# curl

# Python's requests library

# Example Valid Payload (JSON)
# {
#   "username": "alice_wonder",
#   "email": "alice.wonder@example.com",
#   "address": {
#     "street": "123 Wonderland Lane",
#     "city": "Fantasy City",
#     "zip_code": "98765"
#   },
#   "phone_numbers": [
#     {
#       "type": "home",
#       "number": "111-222-3333"
#     },
#     {
#       "type": "mobile",
#       "number": "444-555-6666"
#     }
#   ],
#   "password": "SecurePassword123!"
# }