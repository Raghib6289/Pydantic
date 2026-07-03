# Real-World Scenario: API Input Validation for a Booking System

# Imagine a booking system where a user books a room. You need to validate:

# check_in_date and check_out_date: Must be valid dates, and check_out_date must be after check_in_date.
# number_of_guests: Must be a positive integer. If it's greater than a certain threshold (e.g., 4), an additional fee might apply, or it might be disallowed.
# special_requests: A free-text field, but if it contains certain keywords (e.g., 'party', 'loud'), it should be flagged or rejected.
# Using @validator, you can implement this:

from pydantic import BaseModel, Field, ValidationError, field_validator
from datetime import date

class Booking(BaseModel):
    check_in_date: date
    check_out_date: date
    number_of_guests: int
    special_requests: str | None = None

    @field_validator('check_out_date')
    def check_out_after_check_in(cls, v, info):
        check_in = info.data.get('check_in_date')
        if check_in and v <= check_in:
            raise ValueError('Check-out date must be after check-in date')
        return v

    @field_validator('number_of_guests')
    def guests_within_limit(cls, v):
        if v <= 0:
            raise ValueError('Number of guests must be positive')
        if v > 6:
            raise ValueError('Maximum number of guests is 6')
        return v

    @field_validator('special_requests')
    def check_for_inappropriate_requests(cls, v):
        if v:
            forbidden_keywords = ['party', 'loud', 'event']
            if any(keyword in v.lower() for keyword in forbidden_keywords):
                raise ValueError("Special requests cannot contain words like 'party' or 'loud'")
        return v

# test
try:
    Booking(check_in_date=date(2026,7,2), check_out_date=date(2026,7,1), number_of_guests=2)
except ValidationError as e:
    print('ValidationError:')
    print(e)
else:
    print('No validation error')