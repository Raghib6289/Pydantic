# 1. String Length Constraints:


# You can specify minimum and maximum lengths for strings using min_length and max_length.

from pydantic import BaseModel, Field


class Item(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    description: str | None = Field(default=None, min_length=0, max_length=200)
# In this example:


# Name is a required string (indicated by ... as the default value) that must be between 3 and 50 characters long.
# description is an optional string (| None and default=None) with a maximum length of 200 characters.
# 2. Numeric Range Constraints:

# For numeric types (integers, floats), you can use gt (greater than), ge (greater than or equal to), lt (less than), and le (less than or equal to).

class Product(BaseModel):
    product_id: int
    price: float = Field(..., gt=0.0, le=10000.0)
    stock_quantity: int = Field(default=0, ge=0)

#Here:

# price must be greater than 0.0 and less than or equal to 10000.0.
# stock_quantity defaults to 0 and must be greater than or equal to 0.
# 3. Default Values and Required Fields:

# The default parameter in Field is crucial. If you provide a default value, the field becomes optional. If you use ... (ellipsis) as the default, the field is considered required.

class UserProfile(BaseModel):
    username: str = Field(..., min_length=5)
    email: str
    is_active: bool = Field(default=True)
    bio: str | None = Field(default=None, max_length=500)
# In this case:

# username is required and must be at least 5 characters.
# email is required (no default specified, so it's mandatory).
# is_active defaults to True and is optional.
# bio is optional and can be up to 500 characters.
# 4. Regular Expression Validation:

# For more complex string patterns, you can use the pattern argument with a regular expression.

import re

class Settings(BaseModel):
    api_key: str = Field(..., pattern=r'^[a-zA-Z0-9_-]{32}$') # Example: 32-character alphanumeric key
    version: str = Field(default='1.0.0', pattern=r'^\\d+\\.\\d+\\.\\d+$') # Example: Semantic versioning
# The pattern argument takes a string representing a regular expression. Pydantic uses Python's re module to validate the string against this pattern.

# 5. Field Aliases:

# Sometimes, the field names in your data source might not follow Python conventions (e.g., using `snake_case`). You can use alias to map an external name to your internal field name.

class ConfigEntry(BaseModel):
    setting_name: str = Field(alias='name')
    setting_value: str = Field(alias='value')

# When parsing data:
config_data = {'name': 'timeout', 'value': '60'}
entry = ConfigEntry(**config_data)
print(entry.setting_name) # Output: timeout
print(entry.setting_value) # Output: 60
#Note that when you access fields, you use the Python attribute name (setting_name), not the alias (name).
