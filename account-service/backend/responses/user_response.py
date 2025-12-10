from pydantic import BaseModel
from typing import Optional
from models.user_model import User

class UserResponse(BaseModel):
    userid: int
    name: str
    surname: Optional[str]
    username: str
    gender: str

    @staticmethod
    def from_user(user: User):
        return UserResponse(
            userid=user.userid,
            name=user.name,
            surname=user.surname,
            username=user.username,
            gender=user.gender
        )
