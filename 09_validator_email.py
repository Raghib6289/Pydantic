# What is the `@validator` Decorator?

# The @validator decorator is used to register a method within a Pydantic model as a custom validator for one or more fields. Pydantic will call this method after the field's basic type validation has passed, allowing you to perform more complex checks.

# Why are Custom Validators Important?

# Complex Business Logic: Validate fields based on intricate business rules that go beyond simple type or range checks.
# Cross-Field Validation: Validate a field based on the value of another field in the same model.
# External Data Checks: Perform checks that might involve looking up data in a database or calling an external service (though this should be done carefully to avoid blocking).
# Data Transformation: While primarily for validation, validators can also be used to transform data before it's assigned to the model field.
# Enhanced Error Messages: Provide more specific and user-friendly error messages for custom validation failures.
# Code Organization: Encapsulates complex validation logic within the model itself, keeping related code together.
# How to Implement Custom Validators

# To use the @validator decorator:

# Import validator from pydantic.
# Define a method within your Pydantic model.
# Decorate this method with @validator('field_name_1', 'field_name_2', ...), specifying the field(s) it should validate.
# The method typically receives the value of the field being validated as its first argument.
# The method should return the validated (and potentially transformed) value.
# If validation fails, the method should raise a ValueError (or a subclass like AssertionError). Pydantic will catch this and report it as a validation error.
# Example 1: Validating Email Format (More Robustly)

# While Pydantic has EmailStr, let's say you need a specific email validation logic or want to ensure the domain is allowed.


from pydantic import BaseModel, field_validator, ValidationError
import re

class User(BaseModel):
    email: str

    @field_validator('email')
    def email_must_be_valid(cls, v):
        # Basic regex for email validation
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$', v):
            raise ValueError('Invalid email format')
        # Custom check: disallow certain domains
        if v.lower().endswith('@example.com'):
            raise ValueError('Emails from example.com are not allowed')
        return v

# Test cases
try:
    User(email='test@example.com')
except ValidationError as e:
    print(e)

try:
    User(email='invalid-email')
except ValidationError as e:
    print(e)

try:
    User(email='valid.user@otherdomain.net')
except ValidationError as e:
    print(e)


# Validator Modes: `before`, `after`, `wrap`, `plain`

# The @validator decorator has a pre argument that controls when the validator runs:

# @validator('field', pre=True): Runs before Pydantic's default type validation. Useful for cleaning or transforming input data before Pydantic processes it.
# @validator('field') (default): Runs after Pydantic's default type validation. This is the most common mode.
# @validator('field', always=True): Runs even if the field is not present in the input data (e.g., if it has a default value). Useful for ensuring defaults are also validated or for complex default logic.
# @validator('field', pre=True, always=True): Runs before type validation and always runs.
# The wrap mode is more advanced and allows you to wrap Pydantic's default validation logic. The plain mode bypasses Pydantic's validation entirely for a field, useful when you handle all validation yourself