# Smart Expense Tracker API

A REST API built using FastAPI for managing personal expenses.

## Features

- Create expenses
- View all expenses
- View expense by ID
- Filter expenses by category
- Delete expenses
- Expense summary
- Automatic API documentation
- Pytest API tests
- Docker support

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- Docker
- JSON storage

## Project Structure

```text
smart-expense-tracker/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── storage.py
│   └── service.py
│
├── tests/
│   └── test_api.py
│
├── expenses.json
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
├── AI_NOTES.md
└── .gitignore