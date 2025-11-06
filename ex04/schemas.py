from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class OperationCreate(BaseModel):
    operation: str
    amount: int

class OperationSchema(BaseModel):
    id: int
    operation: str
    amount: int
    created_at: datetime

    class Config:
        orm_mode = True


class AccountSchema(BaseModel):
    id: int
    name: str
    email: str
    balance: float
    operations: Optional[List[OperationSchema]] = []

    class Config:
        orm_mode = True
