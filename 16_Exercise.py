# Practice Exercise: Simulating Validation Failures

# To prepare for the next lesson, try the following:

# Run the FastAPI application from the "Practical Application" section.
# Using your browser's developer tools or a tool like Postman/Insomnia, send requests to the POST /users/ endpoint with various invalid data payloads.
# Observe the structure and content of the 422 Unprocessable Entity responses. Pay close attention to the detail field, which contains the validation error information.
# Try sending requests that trigger different types of validation errors (e.g., invalid email, weak password, missing required field, extra field).
# Note down how the error messages are presented. Are they clear? Could they be improved?
# This hands-on practice will give you a concrete understanding of the errors we'll be learning to handle and customize in the next lesson.


from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

# Pydantic model with validation constraints
class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr
    password: str = Field(..., min_length=8)

@app.post("/users/")
async def create_user(user: User):
    return {"message": "User created successfully", "user": user}

# To run this:
# 1. Install dependencies: pip install fastapi uvicorn email-validator
# 2. Run in terminal: uvicorn main:app --reload
#Go to /docs and check the POST /users/ endpoint. Try sending invalid data to see the validation errors in action.
#Check length constraints, invalid email formats, and missing fields to observe how FastAPI and Pydantic handle validation errors.