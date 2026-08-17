from datetime import date
from typing import List, Optional

from .models import Expense
from .storage import read_expenses, write_expenses


def _convert_to_expense(data: dict) -> Expense:
    return Expense(
        id=data["id"],
        title=data["title"],
        amount=data["amount"],
        category=data["category"],
        date=date.fromisoformat(data["date"])
    )


def _convert_to_dict(expense: Expense) -> dict:
    return {
        "id": expense.id,
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "date": expense.date.isoformat()
    }


def get_all_expenses() -> List[Expense]:
    data = read_expenses()

    return [
        _convert_to_expense(item)
        for item in data
    ]


def get_expense_by_id(expense_id: int) -> Optional[Expense]:
    expenses = get_all_expenses()

    for expense in expenses:
        if expense.id == expense_id:
            return expense

    return None


def add_expense(
    title: str,
    amount: float,
    category: str,
    expense_date: date
) -> Expense:

    expenses = get_all_expenses()

    if expenses:
        new_id = max(
            expense.id for expense in expenses
        ) + 1
    else:
        new_id = 1

    expense = Expense(
        id=new_id,
        title=title,
        amount=amount,
        category=category,
        date=expense_date
    )

    expenses.append(expense)

    write_expenses(
        [_convert_to_dict(item) for item in expenses]
    )

    return expense


def filter_by_category(
    category: str
) -> List[Expense]:

    expenses = get_all_expenses()

    return [
        expense
        for expense in expenses
        if expense.category.lower() == category.lower()
    ]


def delete_expense(expense_id: int) -> bool:

    expenses = get_all_expenses()

    filtered_expenses = [
        expense
        for expense in expenses
        if expense.id != expense_id
    ]

    if len(filtered_expenses) == len(expenses):
        return False

    write_expenses(
        [
            _convert_to_dict(expense)
            for expense in filtered_expenses
        ]
    )

    return True


def get_summary() -> dict:

    expenses = get_all_expenses()

    total_amount = sum(
        expense.amount
        for expense in expenses
    )

    return {
        "total_expenses": len(expenses),
        "total_amount": round(total_amount, 2)
    }