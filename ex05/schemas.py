from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
from enum import Enum

class OperationType(str, Enum):
    credit = "credit"
    debit = "debit"

class OperationSchema(BaseModel):
    id: int
    operation: OperationType
    amount: int
    created_at: datetime

    class Config:
        orm_mode = True

class AccountSchema(BaseModel):
    id: int
    name: str
    email: str
    operations: Optional[List[OperationSchema]] = []

    class Config:
        orm_mode = True