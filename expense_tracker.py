"""Expense Tracker (Console App)
Store expenses in a local JSON file. Supports add, view, delete.
"""

import json
from pathlib import Path
import datetime

DATA_FILE = Path(__file__).parent / "expenses.json"

def load_expenses():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def add_expense():
    desc = input("Description: ").strip()
    while True:
        try:
            amount = float(input("Amount: "))
            break
        except ValueError:
            print("Enter a valid number for amount.")
    date = input("Date (YYYY-MM-DD) [press enter for today]: ").strip()
    if not date:
        date = datetime.date.today().isoformat()
    expense = {"id": int(datetime.datetime.now().timestamp()), "description": desc, "amount": amount, "date": date}
    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added.")

def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded.")
        return
    print("\nID\tDate\tAmount\tDescription")
    for e in expenses:
        print(f"{e['id']}\t{e['date']}\t{e['amount']}\t{e['description']}")
    total = sum(e['amount'] for e in expenses)
    print(f"\nTotal spent: {total:.2f}")

def delete_expense():
    view_expenses()
    try:
        delete_id = int(input("\nEnter ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return
    expenses = load_expenses()
    new = [e for e in expenses if e['id'] != delete_id]
    if len(new) == len(expenses):
        print("ID not found.")
    else:
        save_expenses(new)
        print("Expense deleted.")

def menu():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Delete expense")
        print("4. Exit")
        choice = input("Choose: ").strip()
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            delete_expense()
        elif choice == '4':
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")

if __name__ == '__main__':
    menu()
