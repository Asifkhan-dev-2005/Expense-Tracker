from file_handler import save_expense

def add_expense():
    date=input("Enter date :")
    category=input("Enter the type of expense: ")
    amount=input("Enter the amount spent: ")


    expense=[date,
             category,
             amount,
             ]
    save_expense(expense)

    print("\nExpense added successfully! ")

def display_expenses(expenses):
    if not expenses:
        print("\nNo expense found. ")
        return print("\n ======================ALL EXPENSES======================")

    for expense in expenses:
        print(
            f"Date: {expense[0]} | "
            f"Category: {expense[1]} |"
            f"Amount: ₹{expense[2]}" 
        )