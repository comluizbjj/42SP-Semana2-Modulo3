import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import Base, get_db
from models import Account, Operation, OperationType
from api import app

# Banco de testes (SQLite)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_delete.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

# Dependência de banco para testes
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture
def setup_account():
    """Cria uma conta e operações associadas antes de cada teste"""
    db = TestingSessionLocal()
    db.query(Operation).delete()
    db.query(Account).delete()
    db.commit()

    account = Account(name="Teste", email="teste@example.com")
    db.add(account)
    db.commit()
    db.refresh(account)

    op = Operation(account_id=account.id, operation=OperationType.credit, amount=100)
    db.add(op)
    db.commit()

    account_id = account.id  # captura o ID antes de fechar
    db.close()
    return account_id


def test_delete_existing_account(setup_account):
    account_id = setup_account
    response = client.delete(f"/accounts/{account_id}")
    assert response.status_code == 204

    # Confere se foi removido do banco
    db = TestingSessionLocal()
    account = db.query(Account).filter(Account.id == account_id).first()
    operations = db.query(Operation).filter(Operation.account_id == account_id).all()
    assert account is None
    assert operations == []


def test_delete_nonexistent_account():
    response = client.delete("/accounts/9999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Account not found"}
