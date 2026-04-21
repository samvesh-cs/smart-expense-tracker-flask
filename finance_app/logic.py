import pandas as pd

from finance_app.data import load_budget, load_expenses_df


def calculate_total():
    """Return the full spending total."""
    expenses = load_expenses_df()
    if expenses.empty:
        return 0.0
    return float(expenses["amount"].sum())


def get_category_totals(month=None):
    """Return category totals as a dictionary, optionally for one month."""
    expenses = load_expenses_df()
    if expenses.empty:
        return {}

    if month:
        expenses = _filter_expenses_by_month(expenses, month)
        if expenses.empty:
            return {}

    totals = expenses.groupby("category")["amount"].sum().sort_values(ascending=False)
    return totals.to_dict()


def get_highest_category(category_totals):
    """Return the category with the highest spending."""
    if not category_totals:
        return None

    return max(category_totals, key=category_totals.get)


def get_budget_alert(total, budget=None):
    """Return a budget status string based on current spending."""
    current_budget = load_budget() if budget is None else budget

    if current_budget <= 0:
        return "Budget not set"

    percent_used = round((total / current_budget) * 100, 2)
    if percent_used > 100:
        return "Budget exceeded"
    if percent_used >= 80:
        return "Warning: near budget limit"
    return "Within budget"


def get_monthly_summary():
    """Return a monthly expense summary DataFrame."""
    expenses = load_expenses_df()
    if expenses.empty:
        return pd.DataFrame(columns=["month", "total"])

    valid_dates = expenses.dropna(subset=["date"]).copy()
    if valid_dates.empty:
        return pd.DataFrame(columns=["month", "total"])

    valid_dates["month"] = valid_dates["date"].dt.to_period("M").astype(str)
    summary = (
        valid_dates.groupby("month")["amount"]
        .sum()
        .reset_index()
        .rename(columns={"amount": "total"})
    )
    return summary


def get_latest_month():
    """Return the latest month found in the expense data."""
    monthly_summary = get_monthly_summary()
    if monthly_summary.empty:
        return None
    return monthly_summary["month"].iloc[-1]


def get_monthly_budget_summary():
    """Return month-wise spending with budget comparison details."""
    budget = load_budget()
    monthly_summary = get_monthly_summary()
    if monthly_summary.empty:
        return []

    monthly_records = []
    for item in monthly_summary.to_dict(orient="records"):
        total = float(item["total"])
        if budget > 0:
            percent_used = round((total / budget) * 100, 1)
            remaining = round(budget - total, 2)
            alert = get_budget_alert(total, budget)
        else:
            percent_used = 0.0
            remaining = 0.0
            alert = "Budget not set"

        monthly_records.append(
            {
                "month": item["month"],
                "total": total,
                "budget": float(budget),
                "percent_used": percent_used,
                "remaining": remaining,
                "alert": alert,
            }
        )

    return monthly_records


def get_analysis_data():
    """Return all values needed by the analysis page."""
    total = calculate_total()
    budget = load_budget()
    category_totals = get_category_totals()
    highest_category = get_highest_category(category_totals)
    monthly_summary = get_monthly_budget_summary()

    if budget > 0:
        percent_used = round((total / budget) * 100, 1)
        remaining = round(budget - total, 2)
    else:
        percent_used = 0.0
        remaining = 0.0

    return {
        "total": total,
        "budget": budget,
        "alert": get_budget_alert(total, budget),
        "percent_used": percent_used,
        "remaining": remaining,
        "highest_category": highest_category,
        "category_totals": category_totals,
        "monthly_summary": monthly_summary,
    }


def get_monthly_analysis_data():
    """Return analysis data focused on the latest month only."""
    budget = load_budget()
    monthly_summary = get_monthly_budget_summary()
    active_month = get_latest_month()

    if not active_month:
        return {
            "active_month": None,
            "total": 0.0,
            "budget": budget,
            "alert": "Budget not set" if budget <= 0 else "Within budget",
            "percent_used": 0.0,
            "remaining": budget if budget > 0 else 0.0,
            "highest_category": None,
            "category_totals": {},
            "monthly_summary": [],
        }

    active_month_summary = next(
        (item for item in monthly_summary if item["month"] == active_month),
        None,
    )

    category_totals = get_category_totals(active_month)
    highest_category = get_highest_category(category_totals)

    return {
        "active_month": active_month,
        "total": active_month_summary["total"],
        "budget": active_month_summary["budget"],
        "alert": active_month_summary["alert"],
        "percent_used": active_month_summary["percent_used"],
        "remaining": active_month_summary["remaining"],
        "highest_category": highest_category,
        "category_totals": category_totals,
        "monthly_summary": monthly_summary,
    }


def get_chart_data():
    """Return simple chart-ready data for Chart.js."""
    category_totals = get_category_totals()
    monthly_summary = get_monthly_budget_summary()

    return {
        "category_labels": list(category_totals.keys()),
        "category_values": list(category_totals.values()),
        "monthly_labels": [item["month"] for item in monthly_summary],
        "monthly_values": [item["total"] for item in monthly_summary],
        "monthly_budget_values": [item["budget"] for item in monthly_summary],
    }


def get_monthly_chart_data():
    """Return chart data with category charts for the latest month only."""
    active_month = get_latest_month()
    category_totals = get_category_totals(active_month)
    monthly_summary = get_monthly_budget_summary()

    return {
        "category_labels": list(category_totals.keys()),
        "category_values": list(category_totals.values()),
        "monthly_labels": [item["month"] for item in monthly_summary],
        "monthly_values": [item["total"] for item in monthly_summary],
        "monthly_budget_values": [item["budget"] for item in monthly_summary],
    }


def _filter_expenses_by_month(expenses, month):
    """Return only expenses that belong to the given YYYY-MM month."""
    filtered_expenses = expenses.dropna(subset=["date"]).copy()
    if filtered_expenses.empty:
        return filtered_expenses

    return filtered_expenses[filtered_expenses["date"].dt.to_period("M").astype(str) == month]
