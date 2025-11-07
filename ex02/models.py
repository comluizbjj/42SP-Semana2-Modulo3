# from sqlalchemy import (
#     create_engine, Column, Integer, String, Enum, DateTime, ForeignKey
# )
# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import relationship
# ##from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import declarative_base
# import enum
# from datetime import datetime

# Base = declarative_base()

# class OperationType(enum.Enum):
#     debit = "debit"
#     credit = "credit"


# class Account(Base):
#     __tablename__ = "accounts"

#     id = Column(Integer, primary_key=True)
#     name = Column(String, nullable=False)
#     email = Column(String, nullable=False)

#     operations = relationship("Operation", back_populates="account")

# class Operation(Base):
#     __tablename__ = "operations"

#     id = Column(Integer, primary_key=True, autoincrement=True)
#     account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
#     operation = Column(Enum(OperationType), nullable=False)
#     amount = Column(Integer, nullable=False)
#     created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

#     account = relationship("Account", back_populates="operations")


# def get_engine():
#     DB_USER = "postgres"
#     DB_PASSWORD = "postgres"
#     DB_HOST = "localhost"
#     DB_PORT = "5432"
#     DB_NAME = "ningipoints"

#     DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
#     return create_engine(DATABASE_URL)

from __future__ import annotations  # <--- adicione esta linha!

from sqlalchemy import String, Integer, Enum, DateTime, ForeignKey, create_engine
from sqlalchemy.orm import (
    DeclarativeBase, Mapped, mapped_column, relationship
)
import enum
from datetime import datetime


class Base(DeclarativeBase):  # <--- MUITO IMPORTANTE: use DeclarativeBase
    pass


class OperationType(enum.Enum):
    debit = "debit"
    credit = "credit"


class Account(Base):
    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, nullable=False)

    operations: Mapped[list["Operation"]] = relationship(
        "Operation", back_populates="account"
    )


class Operation(Base):
    __tablename__ = "operations"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    account_id: Mapped[int] = mapped_column(ForeignKey("accounts.id"), nullable=False)
    operation: Mapped[OperationType] = mapped_column(Enum(OperationType), nullable=False)
    amount: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )

    account: Mapped["Account"] = relationship("Account", back_populates="operations")


def get_engine():
    DB_USER = "postgres"
    DB_PASSWORD = "postgres"
    DB_HOST = "localhost"
    DB_PORT = "5432"
    DB_NAME = "ningipoints"

    DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    return create_engine(DATABASE_URL)