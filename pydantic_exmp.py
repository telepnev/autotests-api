from pydantic import BaseModel, EmailStr, Field


class Address(BaseModel):
    street_address: str
    city: str
    zip_code: str = Field(alias='zipCode')


class User(BaseModel):
    id: int
    name: str
    addresses: Address
    email: EmailStr
    is_active: bool = True

user_data = {
    "id": 1,
    "name": "Evgen",
    "email": "evgen@mail.ru",
    "addresses": {
        "street_address": "Mogaisk",
        "city": "Mogaisk",
        "zipCode": "777",
    },
}
user = User(**user_data)

print(user.addresses.zip_code)
