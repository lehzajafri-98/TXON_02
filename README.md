# TXON_02 - Personal Expense Tracker

This is my Week 2 task for the TXON Python Development Internship. It is a command-line personal expense tracker written in Python that stores daily spending records in a local CSV file so the data stays saved even after closing the program.

## Features

- Add Expense: Record a new expense with the date, category, amount, and a short note.
- View All Expenses: Display all saved expenses in a clean table along with the total amount spent.
- Category Summary: Group expenses by category (such as Food, Travel, or Bills) to see where most of the money is going.
- Persistent Storage: Automatically creates and updates an `expenses.csv` file using Python's built-in `csv` module.
- Input Validation: Handles invalid numeric entries and negative amounts without crashing.

## How to Run

1. Make sure Python 3 is installed on your computer.
2. Clone this repository or download `expense_tracker.py`.
3. Open your terminal in the project folder and run:

```bash
python expense_tracker.py
