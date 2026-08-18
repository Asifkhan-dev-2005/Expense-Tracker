def total_spending(expenses):
    total=0

    for expense in expenses:
        total +=float(expense[2])
        print(f"\nTotal sepnding : ₹{total:.2f}")

def category_spending(expenses):
    category=input("Enter the category: ").lower()
    total=0
    for expense in expenses:
        if expense[1].lower()==category:
            total +=float(expense[2])
            print(f"\n Spending on {category}: ₹{total:.2f}")

def highest_expense(expenses):
    if not expenses:
        print("\n No expense found!")
        return

    highest=max(expenses,
                key=lambda expense: float(expense[2]))

    
    print("\nHighest Expense")

    print(f"Category: {highest[1]}")

    print(f"Amount: ₹{highest[2]}")
