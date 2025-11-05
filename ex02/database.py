# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from models import Base, Account, get_engine

# Cria engine e session local
engine = get_engine()
SessionLocal = sessionmaker(bind=engine)

# CRUD: criar conta
def create_account(db: Session, account_id: int, name: str, email: str):
    existing = db.query(Account).filter(Account.id == account_id).first()
    if existing:
        return None  # conflito
    new_account = Account(id=account_id, name=name, email=email)
    db.add(new_account)
    db.commit()
    db.refresh(new_account)
    return new_account