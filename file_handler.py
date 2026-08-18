import csv

FILE_NAME="expenses.csv"

def save_expense(expense):
    """saves expense into the csv file."""
    with open(FILE_NAME,"a",newline="") as file:
        writer=csv.writer(file)
        writer.writerow(expense)    

def load_expenses():
    try:
        with open(FILE_NAME,"r") as file:
            reader=csv.reader(file)
            return list(reader)

    except FileNotFoundError:
        return []    
                