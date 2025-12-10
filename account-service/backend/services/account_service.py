from typing import Optional
from repositories.user_repository import UserRepository
from models.user_model import User

class UserService:

    @staticmethod
    def register(name: str, username: str, password: str, gender: str, surname: Optional[str] = None) -> Optional[User]:
        existing = UserRepository.get_user_by_username(username)
        if existing:
            return None

        return UserRepository.create_user(
            name=name,
            surname=surname,
            username=username,
            password=password,
            gender=gender
        )

    @staticmethod
    def login(username: str, password: str) -> Optional[User]:
        user = UserRepository.get_user_by_username(username)

        if user and user.password == password:
            return user

        return None

    @staticmethod
    def get_user_by_id(userid: int) -> Optional[User]:
        return UserRepository.get_user_by_id(userid)
