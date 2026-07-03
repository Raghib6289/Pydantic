# Hands-on Component 1: Creating Pydantic Models with Nested Structures

# Let's put this into practice. We will create a Pydantic model for a `BlogPost` which includes nested models for `Author` and a list of `Comment` objects. Each comment will also have an `Author`.

# Task:

# Define an Author Pydantic model with fields: user_id (int), username (str), and email (str).
# Define a Comment Pydantic model with fields: comment_id (int), author (Author model), and text (str).
# Define a BlogPost Pydantic model with fields: post_id (int), title (str), content (str), author (Author model), and comments (a List of Comment models).
# Create sample data (as a Python dictionary) that conforms to this nested structure.
# Instantiate the BlogPost model with your sample data and print it to verify.
# This exercise will solidify your understanding of how to build hierarchical data models in Pydantic.


from pydantic import BaseModel, EmailStr
from typing import List

# 1. Define the Author model
class Author(BaseModel):
    user_id: int
    username: str
    email: EmailStr

# 2. Define the Comment model
class Comment(BaseModel):
    comment_id: int
    author: Author
    text: str

# 3. Define the BlogPost model
class BlogPost(BaseModel):
    post_id: int
    title: str
    content: str
    author: Author
    comments: List[Comment]

# 4. Create sample data
data = {
    "post_id": 101,
    "title": "Learning Pydantic",
    "content": "Nested models make data validation easy!",
    "author": {
        "user_id": 1,
        "username": "tech_writer",
        "email": "writer@example.com"
    },
    "comments": [
        {
            "comment_id": 501,
            "author": {
                "user_id": 2,
                "username": "reader_one",
                "email": "reader1@example.com"
            },
            "text": "Great explanation!"
        },
        {
            "comment_id": 502,
            "author": {
                "user_id": 3,
                "username": "dev_guru",
                "email": "guru@example.com"
            },
            "text": "Very helpful examples."
        }
    ]
}

# 5. Instantiate and verify
post = BlogPost(**data)

print(post.model_dump_json(indent=2))