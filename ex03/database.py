# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from models import Base, Account
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/ningipoints")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


def get_all_accounts(db: Session):
    return db.query(Account).all()


def get_account_by_id(db: Session, account_id: int):
    return db.query(Account).filter(Account.id == account_id).first()
