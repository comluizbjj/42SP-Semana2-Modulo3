# api.py
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal, create_account
from schemas import AccountCreate, AccountResponse

app = FastAPI()

# Dependência para injetar sessão do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.put("/accounts", response_model=AccountResponse, status_code=status.HTTP_201_CREATED)
def put_account(account: AccountCreate, db: Session = Depends(get_db)):
    new_account = create_account(db, account.id, account.name, account.email)
    if not new_account:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Account already exists")
    return new_account
