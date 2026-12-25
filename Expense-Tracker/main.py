
import csv
from datetime import datetime
import os

# List to store expenses
expenses = []


# Function to check date
def validate_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# Function to check amount
def validate_amount(amount):
    try:
        return float(amount) > 0
    except ValueError:
        return False


# Function to add expense
def add_expense():
    print("\n--- Add New Expense ---")

    date = input("Enter date (YYYY-MM-DD): ")

    if not validate_date(date):
        print("Invalid date! Please use YYYY-MM-DD format.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    amount = input("Enter amount: ")

    if not validate_amount(amount):
        print("Invalid amount! Enter a positive number.")
        return

    expense = {
        "date": date,
        "category": category,
        "amount": float(amount)
    }

    expenses.append(expense)

    print("Expense added successfully!")


# Function to calculate category totals
def show_totals():
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    print("\n--- Spending by Category ---")

    if not totals:
        print("No expenses recorded.")
    else:
        for category, total in totals.items():
            print(category, ":", round(total, 2))


# Function to save expenses to CSV
def save_expenses():
    file_exists = os.path.exists("expenses.csv")

    with open("expenses.csv", "a", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "amount"]
        )

        if not file_exists or os.path.getsize("expenses.csv") == 0:
            writer.writeheader()

        writer.writerows(expenses)

    expenses.clear()

    print("Expenses saved to expenses.csv successfully!")


# Main program
while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. Show Category Totals")
    print("3. Save Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        show_totals()

    elif choice == "3":
        save_expenses()

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
