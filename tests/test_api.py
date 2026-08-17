from fastapi.testclient import TestClient

from src.main import app


client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Smart Expense Tracker API is running"
    }


def test_create_expense():

    response = client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 150,
            "category": "Food",
            "date": "2026-08-17"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Lunch"
    assert data["amount"] == 150
    assert data["category"] == "Food"


def test_get_expenses():

    response = client.get("/expenses")

    assert response.status_code == 200

    assert isinstance(response.json(), list)


def test_get_expense_not_found():

    response = client.get("/expenses/999999")

    assert response.status_code == 404


def test_category_filter():

    response = client.get("/expenses/category/Food")

    assert response.status_code == 200

    data = response.json()

    for expense in data:
        assert expense["category"].lower() == "food"


def test_summary():

    response = client.get("/summary")

    assert response.status_code == 200

    data = response.json()

    assert "total_expenses" in data
    assert "total_amount" in data


def test_delete_expense():

    create_response = client.post(
        "/expenses",
        json={
            "title": "Test Expense",
            "amount": 100,
            "category": "Test",
            "date": "2026-08-17"
        }
    )

    expense_id = create_response.json()["id"]

    delete_response = client.delete(
        f"/expenses/{expense_id}"
    )

    assert delete_response.status_code == 200