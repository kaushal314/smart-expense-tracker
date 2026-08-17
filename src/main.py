from fastapi import FastAPI, HTTPException

from .schemas import (
    ExpenseCreate,
    ExpenseResponse,
    ExpenseSummary
)

from .service import (
    add_expense,
    get_all_expenses,
    get_expense_by_id,
    filter_by_category,
    delete_expense,
    get_summary
)


app = FastAPI(
    title="Smart Expense Tracker API",
    description="A simple REST API for managing personal expenses.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Smart Expense Tracker API is running"
    }


@app.post(
    "/expenses",
    response_model=ExpenseResponse,
    status_code=201
)
def create_expense(expense: ExpenseCreate):

    return add_expense(
        title=expense.title,
        amount=expense.amount,
        category=expense.category,
        expense_date=expense.date
    )


@app.get(
    "/expenses",
    response_model=list[ExpenseResponse]
)
def get_expenses():

    return get_all_expenses()


@app.get(
    "/expenses/{expense_id}",
    response_model=ExpenseResponse
)
def get_expense(expense_id: int):

    expense = get_expense_by_id(expense_id)

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return expense


@app.get(
    "/expenses/category/{category}",
    response_model=list[ExpenseResponse]
)
def get_expenses_by_category(category: str):

    return filter_by_category(category)


@app.delete("/expenses/{expense_id}")
def remove_expense(expense_id: int):

    deleted = delete_expense(expense_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "message": "Expense deleted successfully"
    }


@app.get(
    "/summary",
    response_model=ExpenseSummary
)
def expense_summary():

    return get_summary()