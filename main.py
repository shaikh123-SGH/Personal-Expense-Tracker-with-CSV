import csv
import os
from datetime import datetime

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]

def create_file():
    """Create the CSV file with headers if it does not exist."""
    if not os.path.exists(FILE) or os.path.getsize(FILE) == 0:
        with open(FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    """Load all expenses from the CSV file."""
    create_file()

    try:
        with open(FILE, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                return []

            reader.fieldnames = [
                name.strip() for name in reader.fieldnames
            ]

            return list(reader)

    except FileNotFoundError:
        return []


def save_expense(row):
    """Save a new expense to the CSV file."""
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(row)


def add_expense():
    print("\n===== ADD NEW EXPENSE =====")

    while True:
        expense_date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(expense_date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD format.")

    categories = ["Food", "Travel", "Study", "Bills", "Fun"]

    print("\nAvailable Categories:")
    for category in categories:
        print("-", category)

    while True:
        category = input("\nEnter category: ").strip()

        if category:
            break
        print("Category cannot be empty.")

    while True:
        description = input("Enter description: ").strip()

        if description:
            break
        print("Description cannot be empty.")

    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount < 0:
                print("Amount cannot be negative.")
            else:
                break

        except ValueError:
            print("Invalid amount! Please enter a number.")

    expense = {
        "date": expense_date,
        "category": category.title(),
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)

    print("\nExpense added successfully!")


def view_expenses(expenses=None):
    print("\n===== ALL EXPENSES =====")

    if expenses is None:
        expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("-" * 75)
    print(f"{'Date':<14} {'Category':<15} {'Description':<25} {'Amount':>12}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<14} "
            f"{expense['category']:<15} "
            f"{expense['description']:<25} "
            f"{float(expense['amount']):>12.2f}"
        )

    print("-" * 75)


def filter_expenses():
    print("\n===== FILTER EXPENSES =====")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("\nEnter your choice: ")

    expenses = load_expenses()

    if not expenses:
        print("No expenses available to filter.")
        return

    if choice == "1":
        category = input("Enter category to filter: ").strip()

        filtered = [
            expense for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

        if filtered:
            view_expenses(filtered)
        else:
            print("No expenses found in this category.")

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")

            filtered = [
                expense for expense in expenses
                if expense["date"][:7] == month
            ]

            if filtered:
                view_expenses(filtered)
            else:
                print("No expenses found for this month.")

        except ValueError:
            print("Invalid month! Please use YYYY-MM format.")

    else:
        print("Invalid choice!")


def expense_summary():
    print("\n===== EXPENSE SUMMARY =====")

    expenses = load_expenses()

    if not expenses:
        print("No expenses available for summary.")
        return

    category_totals = {}

    grand_total = 0
    biggest_expense = max(expenses, key=lambda x: float(x["amount"]))

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

        grand_total += amount

    print("\nCategory-wise Spending:")
    print("-" * 35)

    for category, total in category_totals.items():
        print(f"{category:<20} Rs. {total:.2f}")

    print("-" * 35)

    print(f"Grand Total: Rs. {grand_total:.2f}")

    print("\nBiggest Single Expense:")
    print("Category:", biggest_expense["category"])
    print("Description:", biggest_expense["description"])
    print("Amount: Rs.", biggest_expense["amount"])


def main():
    create_file()

    while True:
        print("\n================================")
        print("   PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select between 1 and 5.")


if __name__ == "__main__":
    main()
