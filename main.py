import json
import os
from datetime import datetime


FILE = "expenses.json"



def load_expenses():
    if not os.path.exists(FILE) or os.stat(FILE).st_size == 0:
        return []
    with open(FILE, "r") as f:
        return json.load(f)



def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=4)



def add_expense():
    try:
        amount = float(input("Enter expense amount: ₹"))
        category = input("Enter category (Food, Travel, Shopping, Bills, Other): ")
        description = input("Enter description: ")

        expense = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        expenses = load_expenses()
        expenses.append(expense)
        save_expenses(expenses)

        print("\n Expense added successfully!\n")
    except ValueError:
        print("\n Invalid amount. Please enter a number.\n")



def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("\n No expenses found.\n")
        return

    print("\n------ All Expenses ------")
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. ₹{exp['amount']} | {exp['category']} | {exp['description']} | {exp['date']}")
    print("---------------------------\n")



def delete_expense():
    expenses = load_expenses()
    if not expenses:
        print("\n No expenses to delete.\n")
        return

    view_expenses()
    try:
        choice = int(input("Enter expense number to delete: "))
        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            save_expenses(expenses)
            print(f"\n Deleted expense: ₹{removed['amount']} ({removed['category']})\n")
        else:
            print("\n Invalid choice.\n")
    except ValueError:
        print("\n Please enter a valid number.\n")



def summary():
    expenses = load_expenses()
    if not expenses:
        print("\n📂 No expenses to summarize.\n")
        return

    summary_dict = {}
    total = 0
    for exp in expenses:
        total += exp["amount"]
        summary_dict[exp["category"]] = summary_dict.get(exp["category"], 0) + exp["amount"]

    print("\n------ Expense Summary ------")
    for cat, amt in summary_dict.items():
        print(f"{cat}: ₹{amt}")
    print(f"TOTAL: ₹{total}")
    print("------------------------------\n")


# Main menu
def main():
    while True:
        print(" Expense Tracker Menu")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Summary")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            summary()
        elif choice == "5":
            print("\n Exiting... Goodbye!\n")
            break
        else:
            print("\n Invalid option. Try again.\n")


if __name__ == "__main__":
    main()
