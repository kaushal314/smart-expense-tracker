from src.models import Expense
from src.schemas import ExpenseCreate
from src.storage import load_expenses, save_expenses


def add_expense(expense: ExpenseCreate):
    expenses = load_expenses()

    next_id = max((e.id for e in expenses), default=0) + 1

    new_expense = Expense(
        id=next_id,
        title=expense.title,
        amount=expense.amount,
        category=expense.category,
        date=expense.date,
    )

    expenses.append(new_expense)
    save_expenses(expenses)

    return new_expense


def get_all_expenses():
    return load_expenses()


def get_expenses_by_category(category: str):
    expenses = load_expenses()

    return [
        expense
        for expense in expenses
        if expense.category.lower() == category.lower()
    ]


def delete_expense(expense_id: int):
    expenses = load_expenses()

    updated = [expense for expense in expenses if expense.id != expense_id]

    if len(updated) == len(expenses):
        return False

    save_expenses(updated)
    return True


def get_summary():
    expenses = load_expenses()

    total = 0.0
    by_category = {}

    for expense in expenses:
        total += expense.amount

        if expense.category in by_category:
            by_category[expense.category] += expense.amount
        else:
            by_category[expense.category] = expense.amount

    return {
        "total": total,
        "by_category": by_category,
    }