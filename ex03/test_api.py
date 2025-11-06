import pytest
from fastapi.testclient import TestClient
from api import app
from database import SessionLocal
from models import Account, Operation, OperationType

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_db():
    db = SessionLocal()
    db.query(Operation).delete()
    db.query(Account).delete()
    db.commit()
    db.close()


def create_sample_account():
    db = SessionLocal()
    acc = Account(id=1, name="João", email="joao@example.com")
    db.add(acc)
    db.commit()
    db.refresh(acc)
    db.close()


def test_get_accounts_empty():
    response = client.get("/accounts")
    assert response.status_code == 204


def test_get_accounts_with_data():
    create_sample_account()
    response = client.get("/accounts")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert data[0]["name"] == "João"


def test_get_account_not_found():
    response = client.get("/accounts/999")
    assert response.status_code == 404


# def test_get_account_with_operations():
#     db = SessionLocal()
#     acc = Account(id=1, name="Maria", email="maria@example.com")
#     db.add(acc)
#     db.commit()
#     db.refresh(acc)


#     op = Operation(account_id=acc.id, operation=OperationType.deposit, amount=100)
#     db.add(op)
#     db.commit()
#     db.refresh(op)
#     db.close()

#     response = client.get("/accounts/1")
#     assert response.status_code == 200
#     data = response.json()
#     assert data["id"] == 1
#     assert len(data["operations"]) == 1
#     assert data["operations"][0]["value"] == 100