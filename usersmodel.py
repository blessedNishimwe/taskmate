# models.py
from pydantic import BaseModel, EmailStr

# For registration input
class UserCreate(BaseModel):
    email: EmailStr
    password: str

# For login input
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# For returning user info (without password)
class UserOut(BaseModel):
    email: EmailStr



