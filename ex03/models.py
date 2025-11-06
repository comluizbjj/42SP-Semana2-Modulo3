# models.py
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Enum
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime
import enum

Base = declarative_base()

class OperationType(enum.Enum):
    debit = "debit"
    credit = "credit"

class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)

    operations = relationship("Operation", back_populates="account", cascade="all, delete-orphan")


class Operation(Base):
    __tablename__ = "operations"

    id = Column(Integer, primary_key=True)
    account_id = Column(Integer, ForeignKey("accounts.id"))
    operation = Column(Enum(OperationType)) # estava type
    amount = Column(Integer) #estava value
    created_at = Column(DateTime, default=datetime.utcnow)

    account = relationship("Account", back_populates="operations")