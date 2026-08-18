from file_handler import load_expenses
from expense_manager import (add_expense, display_expenses)
from reports import (total_spending,category_spending,highest_expense)


def menu():

    while True:

        print("\n==============================")

        print("     PERSONAL EXPENSE TRACKER")

        print("==============================")

        print("1. Add Expense")

        print("2. View Expenses")

        print("3. Total Spending")

        print("4. Category Spending")

        print("5. Highest Expense")

        print("6. Exit")


        choice = input("\nEnter your choice: ")


        expenses = load_expenses()


        if choice == "1":

            add_expense()


        elif choice == "2":

            display_expenses(expenses)


        elif choice == "3":

            total_spending(expenses)


        elif choice == "4":

            category_spending(expenses)


        elif choice == "5":

            highest_expense(expenses)


        elif choice == "6":

            print("\nThank you for using Expense Tracker!")

            break


        else:

            print("\nInvalid choice!")


if __name__ == "__main__":

    menu()