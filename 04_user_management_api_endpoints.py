# Putting It All Together: Practical Application of Pydantic Models
# Now that we've covered the fundamentals of Pydantic models, type hinting, default values, and optional fields, let's consolidate our understanding with a practical, step-by-step guide. This section focuses on implementing the hands-on components we've discussed.

# Scenario: Building a Simple User Management API Endpoint

# We will create a FastAPI application that accepts user data via a POST request, validates it using a Pydantic model, and returns a success message along with the validated user data.

# Prerequisites:

# Python 3.7+ installed.
# pip package installer.
# FastAPI and Uvicorn installed: pip install fastapi uvicorn pydantic
# Step 1: Define Your Pydantic Models

# We'll use the User model we've been refining. Ensure you have the necessary imports.


from pydantic import BaseModel
from typing import List, Optional
from fastapi import FastAPI

class User(BaseModel):
    user_id: int
    username: str
    email: str
    is_active: bool = True
    tags: List[str] = [] # Default to an empty list if not provided
    phone_number: Optional[str] = None
    role: str = 'viewer'

app = FastAPI()

@app.post('/users/')
async def create_user(user: User):
    # FastAPI automatically validates the incoming JSON against the User model.
    # If validation fails, it returns a 422 Unprocessable Entity error response.
    # If validation succeeds, 'user' is a fully validated Pydantic User instance.

    print(f"Received and validated user: {user.username}")
    print(f"User role: {user.role}")
    print(f"User tags: {user.tags}")

    # In a real application, you would typically save this user data to a database.
    # For this example, we'll just return a success message and the received data.

    return {
        "message": "User created successfully!",
        "user_data": user # Pydantic model is automatically serialized to JSON for the response
    }

# Open your web browser and navigate to http://127.0.0.1:8000/docs. This will open the interactive API documentation (Swagger UI).

# You will see the POST /users/ endpoint. Click on it, then click 'Try it out'.

# Test Case 1: Valid Data

# Enter the following JSON payload in the request body:

# {
#   "user_id": 101,
#   "username": "alice_wonder",
#   "email": "alice@example.com",
#   "tags": ["editor", "contributor"],
#   "phone_number": "555-1234"
# }
# Click 'Execute'. You should receive a 200 OK response with a success message and the user data, including the default values for is_active and role.

# Test Case 2: Data with Default Values Used

# Enter the following JSON payload:

# {
#   "user_id": 102,
#   "username": "bob_builder",
#   "email": "bob@example.com",
#   "tags": []
# }
# Click 'Execute'. Notice how is_active defaults to true, role defaults to 'viewer', and phone_number is null.

# Test Case 3: Invalid Data (Missing Required Field)

# Remove the email field from the payload and execute.

# {
#   "user_id": 103,
#   "username": "charlie_chaplin"
#   // email is missing
# }
# You should receive a 422 Unprocessable Entity error response, clearly indicating that the email field is required.

# Test Case 4: Invalid Data (Incorrect Type)

# Change the type of user_id to a string and execute.

# {
#   "user_id": "104",
#   "username": "david_copperfield",
#   "email": "david@example.com",
#   "tags": []
# }
# Again, you will receive a 422 error, specifying that user_id must be an integer.