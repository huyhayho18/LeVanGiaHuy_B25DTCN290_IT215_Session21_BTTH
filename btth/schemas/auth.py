from pydantic import BaseModel,EmailStr

class RegisterUser(BaseModel):
    email: EmailStr
    password: str

class LoginUser(BaseModel):
    email: EmailStr
    password: str

class TokenRespone(BaseModel):
    access_token: str
    token_type: str

class UserRespone(BaseModel):
    id: int
    email: EmailStr

