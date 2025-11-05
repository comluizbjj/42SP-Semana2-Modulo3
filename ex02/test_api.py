# test_api.py
import pytest
from fastapi.testclient import TestClient
from api import app
from database import SessionLocal
from models import Account

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_db():
    """Limpa as tabelas antes de cada teste."""
    db = SessionLocal()
    db.query(Account).delete()
    db.commit()
    db.close()


def test_create_account_success():
    payload = {"id": 1, "name": "João", "email": "joao@example.com"}
    response = client.put("/accounts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "João"
    assert data["email"] == "joao@example.com"


def test_create_account_conflict():
    payload = {"id": 1, "name": "Maria", "email": "maria@example.com"}
    # cria primeiro
    client.put("/accounts", json=payload)
    # tenta criar novamente com mesmo id
    response = client.put("/accounts", json=payload)
    assert response.status_code == 409
    assert response.json()["detail"] == "Account already exists"
