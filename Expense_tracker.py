import csv
import os

FILE_NAME = "expenses.csv"

def initialize_file():
    if not os.path.exists(FILE_NAME):
        file = open(FILE_NAME, "w", newline="")
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Note"])
        file.close()

def add_expense():
    print("\n--- Add New Expense ---")
    date = input("Enter date (YYYY-MM-DD): ").strip()
    category = input("Enter category (Food, Travel, Bills, Other): ").strip()
    
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount! Please enter a numeric value.")
        return

    note = input("Enter short description/note: ").strip()

    file = open(FILE_NAME, "a", newline="")
    writer = csv.writer(file)
    writer.writerow([date, category, amount, note])
    file.close()
    print("Expense saved successfully!")

def view_expenses():
    print("\n--- All Expenses ---")
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.")
        return

    file = open(FILE_NAME, "r")
    reader = csv.reader(file)
    rows = list(reader)
    file.close()

    if len(rows) <= 1:
        print("No expenses found.")
        return

    total = 0
    print("Date         | Category     | Amount     | Note")
    print("-" * 55)
    for row in rows[1:]:
        date = row[0]
        category = row[1]
        amount = float(row[2])
        note = row[3]
        total = total + amount
        print(date.ljust(12) + " | " + category.ljust(12) + " | " + str(amount).ljust(10) + " | " + note)

    print("-" * 55)
    print("Total Spending: " + str(round(total, 2)))

def category_summary():
    print("\n--- Spending by Category ---")
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.")
        return

    file = open(FILE_NAME, "r")
    reader = csv.reader(file)
    rows = list(reader)
    file.close()

    if len(rows) <= 1:
        print("No expenses found.")
        return

    summary = {}
    for row in rows[1:]:
        category = row[1].capitalize()
        amount = float(row[2])
        if category in summary:
            summary[category] = summary[category] + amount
        else:
            summary[category] = amount

    for cat in summary:
        print(cat + ": " + str(round(summary[cat], 2)))

def main():
    initialize_file()
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary by Category")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()