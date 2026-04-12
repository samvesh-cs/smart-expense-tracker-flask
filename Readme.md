# Smart Finance System

> A personal expense tracker built with Python and Tkinter.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Project Structure](#project-structure)
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [How to Use](#how-to-use)
- [Course Outcome Mapping](#course-outcome-mapping)
- [Future Improvements](#future-improvements)

---

## Project Overview

Smart Finance System is a desktop GUI application that helps students and individuals
track their daily expenses, set a monthly budget, and visualize their spending habits
through charts and an analysis report.

Built as a first-year engineering mini project using only Python and its standard/popular
libraries — no database, no web framework, no complexity.

---

## Project Structure

```
finance_app/
│
├── main.py              → GUI, user interaction, all windows and buttons
├── data.py              → File handling (CSV read/write, budget storage)
├── logic.py             → Calculations (totals, categories, alerts, monthly summary)
├── requirements.txt     → All third-party libraries needed to run the project
├── expenses.csv         → Auto-created when first expense is saved
└── budget.txt           → Auto-created when budget is set
```

| File | Responsibility |
|------|---------------|
| `main.py` | Everything the user sees and clicks |
| `data.py` | Everything related to reading and writing files |
| `logic.py` | Everything related to calculations and analysis |
| `requirements.txt` | Lists all libraries so anyone can install them in one command |

---

## Features

| Feature | Description |
|---------|-------------|
| Add Expense | Enter amount, category, date, and description |
| Custom Category | Type your own category when "Others" is selected |
| View Expenses | Scrollable table with row deletion |
| Set Budget | Save a monthly budget limit |
| Budget Alerts | Three states: Within Budget / Near Limit (80%) / Exceeded |
| Financial Analysis | Total spending, category breakdown, budget usage |
| Monthly Summary | Expenses grouped and totalled by month |
| Bar Chart | Category-wise spending visualization |
| Pie Chart | Expense distribution by percentage |
| Clear All Data | Wipes all expense records after confirmation |

---

## Technologies Used

| Library | Version | Purpose | Type |
|---------|---------|---------|------|
| `tkinter` | Built-in | Main GUI framework | Python built-in |
| `ttk` | Built-in | Styled widgets (Treeview, Combobox) | Python built-in |
| `csv` | Built-in | Reading and writing expense data | Python built-in |
| `os` | Built-in | File existence and size checks | Python built-in |
| `tkcalendar` | 1.6.1 | Date picker widget | Third-party |
| `matplotlib` | 3.10.8 | Bar chart and pie chart | Third-party |
| `pillow` | 12.2.0 | Image support (used by tkcalendar) | Third-party |
| `numpy` | 2.4.4 | Numerical support (used by matplotlib) | Third-party |

---

## Installation

### Step 1 — Make sure Python is installed

```bash
python --version
```

You need Python 3.7 or higher.

### Step 2 — Install all required libraries using requirements.txt

```bash
pip install -r requirements.txt
```

This installs everything at once — `tkcalendar`, `matplotlib`, and all their dependencies.

### Step 3 — Place all files in the same folder

```
main.py   data.py   logic.py   requirements.txt
```

---

## How to Run

Open a terminal, navigate to the project folder, and run:

```bash
python main.py
```

> `expenses.csv` and `budget.txt` are created automatically the first time
> you save an expense or set a budget. You do not need to create them manually.

---

## How to Use

**Add Expense** — Click Add Expense, fill in the amount, category, date, and description, then click Save.

**View / Delete** — Click View Expenses to see all records. Select any row and click Delete Selected to remove it.

**Set Budget** — Click Set Budget, enter a number (e.g. `5000`), and save.

**Analysis** — Click Show Analysis to see your total spending, budget usage, category breakdown, and monthly summary.

**Graphs** — Click Show Graphs to open a bar chart and pie chart side by side.

---

## Course Outcome Mapping

| CO | Description | How This Project Satisfies It |
|----|-------------|-------------------------------|
| CO1 | 21st century engineer skills | Built a real working tool that solves a real problem |
| CO2 | Basic Python programming | Functions, loops, conditionals, dictionaries, lists used throughout |
| CO3 | Python packages | `tkcalendar`, `matplotlib`, `csv`, `os`, `tkinter` all used |
| CO4 | Data analytics and visualization | Category totals, monthly summary, bar chart, pie chart |
| CO5 | GUI application development | Full Tkinter GUI with Treeview, Combobox, DateEntry |
| CO6 | Creativity in problem solving | Budget progress tracking, monthly trend analysis |

---

## Future Improvements

- Add income tracking alongside expenses
- Export data to Excel or PDF
- Add a line graph for spending trends over time
- Password-protect the app

---

## Author

**Project:** Smart Finance System  
**Course:** Python Programming (First Year Engineering)  
**Language:** Python 3.x