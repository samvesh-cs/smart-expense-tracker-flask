# Smart Finance System

Smart Finance System is a beginner-friendly Flask expense tracker. It helps you add expenses, set a monthly budget, review spending, and see interactive charts using Chart.js.

## What This Project Does

- Add expenses with amount, category, date, and description
- View all saved expenses in a clean table
- Delete expenses
- Set a monthly budget
- See budget alerts
- Review category totals and monthly summaries
- View interactive bar, pie, and line charts

## Updated Project Structure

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
    └── index.html
```

## Why This Structure Is Better

- `app.py` keeps Flask routes in one place
- `finance_app/data.py` handles file storage only
- `finance_app/logic.py` handles calculations only
- `templates/` stores all HTML files
- `static/css/` stores styling files
- `static/js/` stores JavaScript files
- `data/` stores runtime files like CSV and budget values

This is cleaner than mixing data files, code files, and static files in the same folder.

## Technologies Used

- Python
- Flask
- Pandas
- HTML
- CSS
- JavaScript
- Chart.js

## Installation

1. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```bash
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies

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

- `/` : Dashboard with summary cards and charts
- `/expenses` : Add, view, and delete expenses
- `/budget` : Set budget and check budget status
- `/analysis` : See category totals, monthly summary, and charts

## Features Included

### 1. Add Expense

You can enter:

- Amount
- Category
- Custom category
- Date
- Description

### 2. View Expenses

The expenses page shows all saved records in a table with a delete button for each row.

### 3. Budget Management

You can save a monthly budget and compare it with your total spending.

### 4. Analysis

The analysis page shows:

- Total spending
- Highest category
- Category totals
- Monthly summary
- Remaining budget

### 5. Interactive Charts

The application uses Chart.js for:

- Bar chart for category-wise expenses
- Pie chart for spending distribution
- Line chart for monthly trend

## Notes

- Expense records are stored in `data/expenses.csv`
- Budget is stored in `data/budget.txt`
- The CSV loader also tries to recover simple malformed rows from older saves

## Future Improvements

- Add edit-expense feature
- Replace CSV storage with SQLite
- Add filters by date and category
- Add user login for multi-user support

## Author

**Project:** Smart Finance System  
**Type:** Flask mini project  
**Language:** Python 3.x
