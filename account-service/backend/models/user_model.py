from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class User:
    userid: int
    name: str
    username: str
    password: str
    gender: str  # 'F' or 'M'
    surname: Optional[str] = None
    created_at: Optional[datetime] = None
    
    def to_dict(self):
        return {
            'userid': self.userid,
            'name': self.name,
            'surname': self.surname,
            'username': self.username,
            'gender': self.gender,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
