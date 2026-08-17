import json
from pathlib import Path
from typing import List


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "expenses.json"


def initialize_storage():
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")


def read_expenses() -> List[dict]:
    initialize_storage()

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def write_expenses(expenses: List[dict]):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(
            expenses,
            file,
            indent=4
        )