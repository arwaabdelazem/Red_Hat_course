from models import Expense
from storage import load_expenses, save_expenses


expenses_data = load_expenses()
expenses = []

for item in expenses_data:
    expenses.append(Expense(item["title"], item["amount"]))


while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. Show Expenses & Total")
    print("3. Save & Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            title = input("Enter expense title: ")
            amount = float(input("Enter expense amount: "))

            expense = Expense(title, amount)
            expenses.append(expense)

            print("Expense added successfully!")

        elif choice == "2":
            total = 0

            if len(expenses) == 0:
                print("No expenses found.")

            else:
                print("\nYour Expenses:")

                for expense in expenses:
                    print(expense)
                    total += expense.amount

                print("Total Expenses:", total, "EGP")

        elif choice == "3":
            data = []

            for expense in expenses:
                data.append(expense.to_dict())

            save_expenses(data)
            print("Expenses saved successfully!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

    except ValueError as e:
        print("Error:", e)