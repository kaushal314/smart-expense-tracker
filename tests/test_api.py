from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31"
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Lunch"


def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200


def test_summary():
    response = client.get("/summary")
    assert response.status_code == 200