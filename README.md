# Smart Expense Tracker API

A REST API built with **FastAPI** to manage personal expenses. The application stores expense data in a local JSON file and provides endpoints to create, retrieve, filter, summarize, and delete expenses.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate total expenses by category
- Delete an expense
- Interactive Swagger API documentation

## Project Structure

```
SmartExpenseTracker/
│── README.md
│── AI_NOTES.md
│── requirements.txt
│
├── src/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── storage.py
│   └── service.py
│
└── tests/
    └── test_api.py
```

## Installation

Clone the repository and install the required dependencies.

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

## Run the Tests

```bash
pytest
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| POST | `/expenses` | Add a new expense |
| GET | `/expenses` | Get all expenses |
| GET | `/expenses/category/{category}` | Get expenses by category |
| DELETE | `/expenses/{expense_id}` | Delete an expense |
| GET | `/summary` | Expense summary |

## Storage

Expense data is stored locally in a JSON file (`expenses.json`). No database is required.

## Tech Stack

- Python
- FastAPI
- Pydantic
- Pytest