import json
from pathlib import Path
from dataclasses import asdict
from src.models import Expense

DATA_FILE = Path("expenses.json")


def load_expenses():
    """
    - If file doesn't exist, return empty list.
    - Read JSON.
    - Convert dictionaries to Expense objects.
    """
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r") as file:
        data = json.load(file)

    return [Expense(**expense) for expense in data]


def save_expenses(expenses):
    """
    Save Expense objects as JSON.
    """
    with open(DATA_FILE, "w") as file:
        json.dump(
            [asdict(expense) for expense in expenses],
            file,
            indent=4,
            default=str
        )