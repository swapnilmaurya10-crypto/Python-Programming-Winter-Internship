# Week 4 Mini Project: Personal Expense Tracker
# Saves and loads all expenses from a CSV file (expenses.csv) so data persists.

import calendar
import csv
from datetime import datetime
import os

CSV_FILE = "expenses.csv"

SAMPLE_EXPENSES = [
    {"date": "2026-12-01", "category": "Food", "amount": 180.0},
    {"date": "2026-12-02", "category": "Transport", "amount": 90.0},
    {"date": "2026-12-03", "category": "Education", "amount": 650.0},
    {"date": "2026-12-05", "category": "Food", "amount": 240.0},
    {"date": "2026-12-06", "category": "Entertainment", "amount": 320.0},
    {"date": "2026-12-08", "category": "Utilities", "amount": 750.0},
    {"date": "2026-12-10", "category": "Food", "amount": 150.0},
    {"date": "2026-12-11", "category": "Transport", "amount": 120.0},
    {"date": "2026-12-13", "category": "Food", "amount": 420.0},
    {"date": "2026-12-14", "category": "Education", "amount": 499.0},
    {"date": "2026-12-16", "category": "Transport", "amount": 80.0},
    {"date": "2026-12-18", "category": "Food", "amount": 210.0},
    {"date": "2026-12-19", "category": "Entertainment", "amount": 280.0},
    {"date": "2026-12-21", "category": "Utilities", "amount": 399.0},
    {"date": "2026-12-23", "category": "Food", "amount": 310.0},
    {"date": "2026-12-25", "category": "Entertainment", "amount": 550.0},
    {"date": "2026-12-27", "category": "Transport", "amount": 140.0},
    {"date": "2026-12-29", "category": "Food", "amount": 195.0},
]


def load_expenses(filename=CSV_FILE):
    """Load expenses from CSV file; return empty list if file is missing."""
    expenses = []
    if not os.path.exists(filename):
        return expenses
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            expenses.append({
                "date": row["date"],
                "category": row["category"],
                "amount": float(row["amount"]),
            })
    return expenses


def save_expenses(expenses, filename=CSV_FILE):
    """Save all expenses to the CSV file with headers."""
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "category", "amount"])
        writer.writeheader()
        for exp in expenses:
            writer.writerow({
                "date": exp["date"],
                "category": exp["category"],
                "amount": f"{exp['amount']:.2f}",
            })


def init_sample_data(filename=CSV_FILE):
    """Create CSV with 18 sample expenses if no file exists yet."""
    if not os.path.exists(filename):
        save_expenses(SAMPLE_EXPENSES, filename)
        print(f"Created '{filename}' with {len(SAMPLE_EXPENSES)} sample expenses.")
    return load_expenses(filename)


def add_expense(expenses, filename=CSV_FILE):
    """Prompt the user, validate inputs, append expense, and save to CSV."""
    date_str = input("Enter date (YYYY-MM-DD): ").strip()
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    category = input("Enter category (e.g., Food, Transport): ").strip().title()
    if not category:
        print("Category cannot be empty.")
        return

    amount_str = input("Enter amount (Rs.): ").strip()
    try:
        amount = float(amount_str)
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Invalid amount. Please enter a positive number.")
        return

    expenses.append({"date": date_str, "category": category, "amount": amount})
    save_expenses(expenses, filename)
    print(f"Saved: {date_str} | {category} | Rs. {amount:.2f}")


def view_expenses(expenses):
    """Display all expenses sorted by date."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    print(f"\n{'No.':<4} {'Date':<12} {'Category':<15} {'Amount (Rs.)':>12}")
    print("-" * 46)
    for i, exp in enumerate(sorted(expenses, key=lambda x: x["date"]), start=1):
        print(f"{i:<4} {exp['date']:<12} {exp['category']:<15} {exp['amount']:>12.2f}")


def get_category_totals(expenses):
    """Return a dictionary mapping each category to its total amount."""
    totals = {}
    for exp in expenses:
        cat = exp["category"]
        totals[cat] = totals.get(cat, 0.0) + exp["amount"]
    return totals


def show_category_totals(expenses):
    """Print total spent per category sorted from highest to lowest."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    totals = get_category_totals(expenses)
    grand_total = sum(totals.values())
    print(f"\n{'Category':<16} {'Total (Rs.)':>12} {'Share':>8}")
    print("-" * 38)
    for cat, amt in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        pct = (amt / grand_total) * 100
        print(f"{cat:<16} {amt:>12.2f} {pct:>7.1f}%")
    print("-" * 38)
    print(f"{'Grand Total':<16} {grand_total:>12.2f} {'100.0%':>8}")


def show_monthly_summary(expenses):
    """Print total spent, highest category, and average per day for a month."""
    month_str = input("Enter month (YYYY-MM, e.g. 2026-12): ").strip()
    try:
        dt = datetime.strptime(month_str, "%Y-%m")
    except ValueError:
        print("Invalid month format. Please use YYYY-MM.")
        return

    month_items = [e for e in expenses if e["date"].startswith(month_str)]
    if not month_items:
        print(f"No expenses found for {month_str}.")
        return

    totals = get_category_totals(month_items)
    total_spent = sum(totals.values())
    highest_cat = max(totals, key=totals.get)
    days_in_month = calendar.monthrange(dt.year, dt.month)[1]
    avg_per_day = total_spent / days_in_month
    month_name = dt.strftime("%B %Y")

    print(f"\n=== Monthly Summary: {month_name} ===")
    print(f"Entries Recorded : {len(month_items)}")
    print(f"Total Spent      : Rs. {total_spent:.2f}")
    print(f"Highest Category : {highest_cat} (Rs. {totals[highest_cat]:.2f})")
    print(f"Average Per Day  : Rs. {avg_per_day:.2f} (across {days_in_month} days)")


def main():
    """Run the Expense Tracker menu loop."""
    expenses = init_sample_data(CSV_FILE)
    while True:
        print("\n=== Expense Tracker Menu ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Total Spent per Category")
        print("4. Monthly Summary")
        print("5. Exit")
        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_category_totals(expenses)
        elif choice == "4":
            show_monthly_summary(expenses)
        elif choice == "5":
            print("All data saved to 'expenses.csv'. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
