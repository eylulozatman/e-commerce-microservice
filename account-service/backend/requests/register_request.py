from pydantic import BaseModel
from typing import Optional

class RegisterRequest(BaseModel):
    name: str
    surname: Optional[str] = None
    username: str
    password: str
    gender: str
