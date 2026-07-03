# Handling Nested Models during Serialization:

# When serializing models with nested structures, .model_dump() and .model_dump_json() handle them recursively by default.

from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str

class UserWithAddress(BaseModel):
    id: int
    address: Address

address = Address(street='123 Main St', city='Anytown')
user = UserWithAddress(id=1, address=address)

user_dict = user.model_dump()
print(user_dict)

user_json = user.model_dump_json(indent=2)
print(user_json)