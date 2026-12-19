import json


def load_expenses(filename="expenses.json"):
    try:
        with open(filename, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []


def save_expenses(expenses, filename="expenses.json"):
    with open(filename, "w") as file:
        json.dump(expenses, file, indent=2)