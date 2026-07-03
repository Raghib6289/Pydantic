# Hands-on Component 2 (Continued): Implementing Custom Validation for Specific Fields

# We will now extend the ProductReview model from the previous section to include custom validation logic using the @validator decorator.

# Task:

# Modify the ProductReview model.
# Add a custom validator for the comment field. If the comment contains the word 'terrible', raise a ValueError indicating that such strong negative language is not permitted.
# Add a custom validator for the rating field. If the rating is 1, ensure the comment is not empty. This is a cross-field validation.
# Create a dictionary for a review where the rating is 1 and the comment is empty. Attempt to instantiate ProductReview and observe the error.
# Create a dictionary for a review where the comment contains the word 'terrible'. Attempt to instantiate ProductReview and observe the error.
# This hands-on part will reinforce your ability to implement complex validation rules that go beyond simple constraints.


from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional

class ProductReview(BaseModel):
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = None

    # 1. Custom validator for the 'comment' field
    @field_validator('comment')
    @classmethod
    def check_for_negative_language(cls, v: str) -> str:
        if v and 'terrible' in v.lower():
            raise ValueError("Strong negative language ('terrible') is not permitted.")
        return v

    # 2. Cross-field validation for 'rating' and 'comment'
    @model_validator(mode='after')
    def validate_empty_comment_on_low_rating(self) -> 'ProductReview':
        if self.rating == 1 and not self.comment:
            raise ValueError("A comment is required when the rating is 1.")
        return self

# --- Testing the Implementation ---

# Test Case 1: Rating is 1 and comment is empty (Expect Error)
try:
    review1 = ProductReview(rating=1, comment="")
except ValueError as e:
    print(f"Test 1 Error: {e}")

# Test Case 2: Comment contains 'terrible' (Expect Error)
try:
    review2 = ProductReview(rating=5, comment="This product is terrible!")
except ValueError as e:
    print(f"Test 2 Error: {e}")

# Valid Case
review3 = ProductReview(rating=5, comment="Excellent product!")
print(f"Success: {review3}")