import csv
import os

FILE_NAME = "expenses.csv"
BUDGET_FILE = "budget.txt"


def save_expense(amount, category, date, desc):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount, category, date, desc])


def load_expenses():
    data = []
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                data.append(row)
    except FileNotFoundError:
        pass
    return data


def overwrite_expenses(data):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)


def clear_expenses():
    open(FILE_NAME, "w").close()


def save_budget(amount):
    with open(BUDGET_FILE, "w") as file:
        file.write(str(amount))


def load_budget():
    try:
        with open(BUDGET_FILE, "r") as file:
            return float(file.read())
    except:
        return 0