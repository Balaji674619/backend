from pydantic import BaseModel
from typing import Optional

class userBase(BaseModel):
    username: str
    phone_number: int
    is_active: bool = False

class userCreate(userBase):
    pass

class user(userBase):
    id: int
    password: Optional[str] = None
    class Config:
        from_attributes = True
