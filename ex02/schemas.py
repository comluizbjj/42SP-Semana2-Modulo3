from pydantic import BaseModel, EmailStr

class AccountCreate(BaseModel):
    id: int
    name: str
    email: EmailStr

class AccountResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        orm_mode = True
