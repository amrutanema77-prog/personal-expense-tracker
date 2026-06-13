# Personal Expense Tracker
# Course-End Project | Simplilearn

import csv
import os

# ─────────────────────────────────────────────
# Global data structures
# ─────────────────────────────────────────────
expenses = []          # List of expense dictionaries
monthly_budget = 0.0   # Monthly budget amount
FILE_NAME = "expenses.csv"


# ─────────────────────────────────────────────
# 1. ADD AN EXPENSE
# ─────────────────────────────────────────────
def add_expense():
    """Prompt the user for expense details and store them in the expenses list."""
    print("\n--- Add New Expense ---")

    date = input("Enter the date of the expense (YYYY-MM-DD): ").strip()
    category = input("Enter the category (e.g., Food, Travel, Shopping): ").strip()

    amount_input = input("Enter the amount spent: ").strip()
    try:
        amount = float(amount_input)
    except ValueError:
        print("Invalid amount entered. Please enter a numeric value.")
        return

    description = input("Enter a brief description: ").strip()

    # Validate required fields
    if not date or not category or not description:
        print("Error: All fields (date, category, amount, description) are required.")
        return

    # Store expense as a dictionary and append to the list
    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }
    expenses.append(expense)
    print(f"\nExpense added successfully: {expense}")


# ─────────────────────────────────────────────
# 2. VIEW EXPENSES
# ─────────────────────────────────────────────
def view_expenses():
    """Display all stored expenses with validation."""
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'No.':<5} {'Date':<15} {'Category':<15} {'Amount':>10}  {'Description'}")
    print("-" * 65)

    count = 0
    for i, expense in enumerate(expenses, start=1):
        # Validate that each required field is present
        if not expense.get("date") or not expense.get("category") \
                or not expense.get("amount") or not expense.get("description"):
            print(f"{i:<5} [Incomplete entry - skipped]")
            continue

        print(f"{i:<5} {expense['date']:<15} {expense['category']:<15}"
              f" {expense['amount']:>10.2f}  {expense['description']}")
        count += 1

    print("-" * 65)
    print(f"Total valid entries displayed: {count}")


# ─────────────────────────────────────────────
# 3. SET BUDGET
# ─────────────────────────────────────────────
def set_budget():
    """Allow the user to input a monthly budget."""
    global monthly_budget
    print("\n--- Set Monthly Budget ---")

    budget_input = input("Enter your total monthly budget amount: ").strip()
    try:
        monthly_budget = float(budget_input)
        print(f"Monthly budget set to: {monthly_budget:.2f}")
    except ValueError:
        print("Invalid input. Please enter a numeric value.")


# ─────────────────────────────────────────────
# 4. TRACK BUDGET
# ─────────────────────────────────────────────
def track_budget():
    """Calculate total expenses and compare them against the monthly budget."""
    print("\n--- Track Budget ---")

    if monthly_budget == 0.0:
        print("No budget has been set. Please set a monthly budget first (Option 3).")
        return

    # Calculate total expenses
    total_expenses = calculate_total_expenses()

    print(f"Monthly Budget   : {monthly_budget:.2f}")
    print(f"Total Expenses   : {total_expenses:.2f}")

    if total_expenses > monthly_budget:
        overspent = total_expenses - monthly_budget
        print(f"Warning: You have exceeded your budget by {overspent:.2f}!")
    else:
        remaining = monthly_budget - total_expenses
        print(f"You have {remaining:.2f} left for the month.")


def calculate_total_expenses():
    """Return the sum of all expense amounts."""
    total = 0.0
    for expense in expenses:
        if expense.get("amount"):
            total += expense["amount"]
    return total


# ─────────────────────────────────────────────
# 5. SAVE EXPENSES TO CSV
# ─────────────────────────────────────────────
def save_expenses():
    """Save all expenses to a CSV file."""
    print("\n--- Save Expenses ---")

    if not expenses:
        print("No expenses to save.")
        return

    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        # Write the header row
        writer.writerow(["date", "category", "amount", "description"])
        # Write each expense as a row
        for expense in expenses:
            writer.writerow([
                expense.get("date", ""),
                expense.get("category", ""),
                expense.get("amount", ""),
                expense.get("description", "")
            ])

    print(f"Expenses saved successfully to '{FILE_NAME}'.")


# ─────────────────────────────────────────────
# 6. LOAD EXPENSES FROM CSV
# ─────────────────────────────────────────────
def load_expenses():
    """Load expenses from the CSV file when the program starts."""
    global expenses

    if not os.path.exists(FILE_NAME):
        return  # No saved file yet; start fresh

    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                expense = {
                    "date": row["date"],
                    "category": row["category"],
                    "amount": float(row["amount"]),
                    "description": row["description"]
                }
                expenses.append(expense)
            except (ValueError, KeyError):
                # Skip rows that cannot be parsed correctly
                continue

    if expenses:
        print(f"Loaded {len(expenses)} expense(s) from '{FILE_NAME}'.")


# ─────────────────────────────────────────────
# 7. DISPLAY MENU
# ─────────────────────────────────────────────
def display_menu():
    """Display the interactive menu options."""
    print("\n========================================")
    print("       Personal Expense Tracker         ")
    print("========================================")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Set Budget")
    print("4. Track Budget")
    print("5. Save Expenses")
    print("6. Exit")
    print("========================================")


# ─────────────────────────────────────────────
# MAIN PROGRAM
# ─────────────────────────────────────────────
def main():
    """Main function to run the expense tracker application."""
    # Load any previously saved expenses on startup
    load_expenses()

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            set_budget()
        elif choice == "4":
            track_budget()
        elif choice == "5":
            save_expenses()
        elif choice == "6":
            save_expenses()
            print("\nExpenses saved. Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


# Entry point
if __name__ == "__main__":
    main()
