# Smart Finance System

Smart Finance System is a beginner-friendly Flask expense tracker with a dark dashboard UI and interactive Chart.js charts. It lets you add expenses, manage a monthly budget, review the current month’s spending, and compare each month against the saved budget limit.

## What This Project Does

- Add expenses with amount, category, date, and description
- View and delete saved expenses
- Set a monthly budget limit
- Show current-month expense totals on the dashboard
- Show current-month budget usage
- Show current-month category analysis
- Show a separate month-wise budget summary page
- Display interactive bar, pie, and line charts with Chart.js

## Current Project Structure

```text
smart_expense_tracker/
├── app.py
├── requirements.txt
├── Readme.md
├── data/
│   ├── budget.txt
│   └── expenses.csv
├── finance_app/
│   ├── __init__.py
│   ├── data.py
│   └── logic.py
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── charts.js
└── templates/
    ├── analysis.html
    ├── base.html
    ├── budget.html
    ├── expenses.html
    ├── index.html
    └── monthly_summary.html
```

## Why This Structure Is Better

- `app.py` contains the Flask routes
- `finance_app/data.py` handles CSV and budget file storage only
- `finance_app/logic.py` handles calculations and summary logic only
- `templates/` stores all Jinja2 HTML templates
- `static/css/` stores styling files
- `static/js/` stores reusable chart JavaScript
- `data/` stores runtime files like `expenses.csv` and `budget.txt`

This keeps the project cleaner than mixing app code, static files, and saved data together.

## Technologies Used

- Python
- Flask
- Pandas
- HTML
- CSS
- JavaScript
- Chart.js

## Installation

1. Create a virtual environment

```bash
python -m venv .venv
```

2. Activate it

Windows PowerShell:

```bash
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

## How To Run

From the project folder:

```bash
python app.py
```

Then open the local Flask URL shown in the terminal, usually:

```text
http://127.0.0.1:5000
```

## Main Routes

- `/`
  Dashboard showing the **current month’s** expense total, budget used this month, current-month category snapshot, and current-month category charts.

- `/expenses`
  Add a new expense, view all saved expenses, and delete any row.

- `/budget`
  Set the monthly budget and view the **current month’s** budget overview.

- `/analysis`
  Shows **current month** analysis only:
  - monthly spending for the latest month
  - highest category for that month
  - current month budget alert
  - current month category totals
  - current month bar and pie charts

- `/monthly-summary`
  Dedicated page for **all months**:
  - month-wise spending vs budget
  - monthly trend chart
  - monthly summary list

## Features Included

### 1. Add Expense

You can enter:

- Amount
- Category
- Custom category when needed
- Date
- Description

### 2. View Expenses

The expenses page shows all saved records in a table with a delete button for each row.

### 3. Budget Management

You can save a monthly budget and compare it with the **current month’s** spending.

### 4. Dashboard

The dashboard shows:

- Current month expense total
- Monthly budget
- Budget used this month
- Current month category snapshot
- Current month category charts

### 5. Analysis

The analysis page focuses on the **latest month** in the data and shows:

- Monthly spending
- Highest category
- Budget alert
- Remaining budget for the month
- Category totals for that month
- Bar and pie charts for that month

### 6. Monthly Summary

The Monthly Summary page shows:

- Month-wise spending vs budget
- Line chart for monthly spending vs budget
- Month-wise percentage used and remaining amount

### 7. Interactive Charts

The app uses Chart.js for:

- Bar chart for category-wise expenses
- Pie chart for category distribution
- Line chart for monthly spending vs budget

## Notes

- Expense records are stored in `data/expenses.csv`
- Budget is stored in `data/budget.txt`
- The data loader also tries to recover simple malformed CSV rows from older saves
- The current dataset includes dummy/sample data for better chart visualization

## Future Improvements

- Add edit-expense feature
- Add filter by month or category on the expenses page
- Replace CSV storage with SQLite
- Add authentication for multiple users
- Export reports to PDF or Excel

## Author

**Project:** Smart Finance System  
**Type:** Flask mini project  
**Language:** Python 3.x
