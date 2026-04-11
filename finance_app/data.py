import csv

FILE_NAME = "expenses.csv"
BUDGET_FILE = "budget.txt"

def save_budget(amount):
    with open(BUDGET_FILE, "w") as file:
        file.write(str(amount))

def load_budget():
    try:
        with open(BUDGET_FILE, "r") as file:
            return float(file.read())
    except:
        return 0  
        # default set to zero

def save_expense(amount,category,data,desc):
    with open(FILE_NAME,"a",newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount,category,data,desc])


def load_expenses():
    data = []

    try:
        with open(FILE_NAME,"r") as file:
            reader = csv.reader(file)

            for row in reader:
                data.append(row)
    except FileNotFoundError:
        pass

    return data

