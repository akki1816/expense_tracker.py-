
import csv
import os
from collections import defaultdict
from datetime import datetime
import calendar

FILE_NAME = "expenses.csv"


def load_expenses():
    expenses = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expenses.append({
                    "date": row["date"],
                    "category": row["category"],
                    "amount": float(row["amount"])
                })

    return expenses


def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["date", "category", "amount"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses):
    expense_date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ").strip().title()
    amount = float(input("Enter amount: "))

    datetime.strptime(expense_date, "%Y-%m-%d")

    expenses.append({
        "date": expense_date,
        "category": category,
        "amount": amount
    })

    save_expenses(expenses)
    print("Expense added successfully!")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\nDate        Category       Amount")
    print("----------------------------------")

    for item in expenses:
        print(
            f'{item["date"]:<12} '
            f'{item["category"]:<14} '
            f'₹{item["amount"]:.2f}'
        )


def category_summary(expenses):
    totals = defaultdict(float)

    for item in expenses:
        totals[item["category"]] += item["amount"]

    print("\nCategory-wise Summary")

    for category, total in sorted(totals.items()):
        print(f"{category:<14} ₹{total:.2f}")


def monthly_summary(expenses, month):
    selected = [
        e for e in expenses
        if e["date"].startswith(month)
    ]

    if not selected:
        print("No expenses for this month.")
        return

    total = sum(e["amount"] for e in selected)

    category_totals = defaultdict(float)

    for item in selected:
        category_totals[item["category"]] += item["amount"]

    highest = max(category_totals, key=category_totals.get)

    year, mon = map(int, month.split("-"))
    days = calendar.monthrange(year, mon)[1]

    print(f"\nMonthly Summary: {month}")
    print(f"Total spent: ₹{total:.2f}")
    print(
        f"Highest spending category: "
        f"{highest} (₹{category_totals[highest]:.2f})"
    )
    print(f"Average spent per calendar day: ₹{total / days:.2f}")


def main():
    expenses = load_expenses()

    if not expenses:
        sample_expenses = [
            ("2026-12-01", "Food", 250),
            ("2026-12-02", "Travel", 120),
            ("2026-12-03", "Shopping", 650),
            ("2026-12-04", "Food", 180),
            ("2026-12-05", "Education", 500),
            ("2026-12-06", "Bills", 900),
            ("2026-12-07", "Food", 220),
            ("2026-12-08", "Travel", 150),
            ("2026-12-09", "Healthcare", 300),
            ("2026-12-10", "Shopping", 400),
            ("2026-12-11", "Food", 200),
            ("2026-12-12", "Education", 350),
            ("2026-12-13", "Bills", 750),
            ("2026-12-14", "Travel", 100),
            ("2026-12-15", "Food", 270)
        ]

        expenses = [
            {"date": d, "category": c, "amount": a}
            for d, c, a in sample_expenses
        ]

        save_expenses(expenses)

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category-wise Summary")
        print("4. Monthly Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                add_expense(expenses)
            except ValueError:
                print("Invalid input. Use YYYY-MM-DD and a valid amount.")

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            category_summary(expenses)

        elif choice == "4":
            month = input("Enter month (YYYY-MM): ")

            try:
                datetime.strptime(month, "%Y-%m")
                monthly_summary(expenses, month)
            except ValueError:
                print("Invalid month. Use YYYY-MM.")

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
