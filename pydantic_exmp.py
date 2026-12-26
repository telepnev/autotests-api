from pydantic import BaseModel, StrictBool


class UserResponseModel(BaseModel):
    id: str
    username: str
    email: str
    is_active: bool


response = {
    "id": "1",
    "username": "username",
    "email": "email",
    "is_active": 0   # такаое пройдет
    #"is_active": StrictBool  # уже не пройдет
}

user = UserResponseModel(**response)

print(user.is_active)