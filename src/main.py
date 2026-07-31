from fastapi import FastAPI, HTTPException
from typing import List

from src.schemas import ExpenseCreate, ExpenseResponse, ExpenseSummary
from src.service import (
    add_expense,
    get_all_expenses,
    get_expenses_by_category,
    delete_expense,
    get_summary,
)

app = FastAPI(title="Smart Expense Tracker")


@app.get("/")
def home():
    return {"message": "Welcome to Smart Expense Tracker API"}


@app.post("/expenses", response_model=ExpenseResponse)
def create_expense(expense: ExpenseCreate):
    return add_expense(expense)


@app.get("/expenses", response_model=List[ExpenseResponse])
def read_expenses():
    return get_all_expenses()


@app.get("/expenses/category/{category}", response_model=List[ExpenseResponse])
def read_by_category(category: str):
    return get_expenses_by_category(category)


@app.delete("/expenses/{expense_id}")
def remove_expense(expense_id: int):
    if not delete_expense(expense_id):
        raise HTTPException(status_code=404, detail="Expense not found")

    return {"message": "Expense deleted successfully"}


@app.get("/summary", response_model=ExpenseSummary)
def summary():
    return get_summary()