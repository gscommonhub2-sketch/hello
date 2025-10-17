import json
from typing import List, Dict

DATA_FILE = "expenses.json"

def add_expense(description: str, amount: float) -> None:
    """Adds a new expense to the data file."""
    expense = {"description": description, "amount": amount}
    expenses = get_all_expenses()
    expenses.append(expense)
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def get_all_expenses() -> List[Dict]:
    """Retrieves all expenses from the data file."""
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []