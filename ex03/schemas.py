# schemas.py
from pydantic import BaseModel, EmailStr, ConfigDict
from typing import List, Optional
from datetime import datetime

class OperationResponse(BaseModel):
    id: int
    operation: str
    amount: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AccountResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


class AccountDetailResponse(AccountResponse):
    operations: List[OperationResponse] = []
