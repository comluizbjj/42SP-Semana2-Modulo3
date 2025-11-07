import pytest
from fastapi.testclient import TestClient
from api import app, get_db
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Account, Operation

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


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
    db = TestingSessionLocal()
    # limpa o conteúdo das tabelas antes de cada teste
    db.query(Operation).delete()
    db.query(Account).delete()
    db.commit()

    account = Account(name="Teste", email="teste@example.com")
    db.add(account)
    db.commit()
    db.refresh(account)
    db.close()
    return account.id


def test_post_operation_success(setup_account):
    account_id = setup_account
    response = client.post(
        f"/accounts/{account_id}/operations",
        json={"operation": "debit", "amount": 100}
    )
    assert response.status_code == 201
    assert response.json()["operation"] == "debit"
    assert response.json()["amount"] == 100


def test_post_operation_account_not_found():
    response = client.post("/accounts/999/operations", json={"operation": "credit", "amount": 50})
    assert response.status_code == 404


def test_get_operations_with_data(setup_account):
    account_id = setup_account
    client.post(f"/accounts/{account_id}/operations", json={"operation": "credit", "amount": 200})
    response = client.get(f"/accounts/{account_id}/operations")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_operations_no_data(setup_account):
    account_id = setup_account
    response = client.get(f"/accounts/{account_id}/operations")
    assert response.status_code == 204