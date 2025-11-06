# api.py
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal, get_all_accounts, get_account_by_id
from schemas import AccountResponse, AccountDetailResponse
from typing import List
from fastapi import Response

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/accounts", response_model=List[AccountResponse])
def list_accounts(db: Session = Depends(get_db)):
    accounts = get_all_accounts(db)
    if not accounts:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    return accounts


@app.get("/accounts/{account_id}", response_model=AccountDetailResponse)
def get_account(account_id: int, db: Session = Depends(get_db)):
    account = get_account_by_id(db, account_id)
    if not account:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
    return account