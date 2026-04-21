from flask import Flask, flash, redirect, render_template, request, url_for

from finance_app.data import delete_expense, load_budget, load_expenses, save_budget, save_expense
from finance_app.logic import (
    get_analysis_data,
    get_chart_data,
    get_monthly_budget_summary,
    get_monthly_analysis_data,
    get_monthly_chart_data,
)


app = Flask(__name__)
app.secret_key = "smart-finance-system-secret-key"


def validate_expense_form(form_data):
    """Validate expense form input and return clean values."""
    amount_text = form_data.get("amount", "").strip()
    category = form_data.get("category", "").strip()
    custom_category = form_data.get("custom_category", "").strip()
    date = form_data.get("date", "").strip()
    description = form_data.get("description", "").strip()

    if not amount_text or not category or not date:
        return None, "Amount, category, and date are required."

    try:
        amount = float(amount_text)
    except ValueError:
        return None, "Amount must be a valid number."

    if amount <= 0:
        return None, "Amount must be greater than 0."

    if category == "Others":
        if not custom_category:
            return None, "Please enter a custom category."
        category = custom_category

    return {
        "amount": amount,
        "category": category,
        "date": date,
        "description": description,
    }, None


def validate_budget_form(form_data):
    """Validate budget input."""
    budget_text = form_data.get("budget", "").strip()
    if not budget_text:
        return None, "Budget is required."

    try:
        budget = float(budget_text)
    except ValueError:
        return None, "Budget must be a valid number."

    if budget <= 0:
        return None, "Budget must be greater than 0."

    return budget, None


@app.route("/")
def home():
    """Show the dashboard with key finance data."""
    analysis = get_monthly_analysis_data()
    chart_data = get_monthly_chart_data()
    return render_template(
        "index.html",
        analysis=analysis,
        chart_data=chart_data,
    )


@app.route("/expenses", methods=["GET", "POST"])
def expenses():
    """Show expense table and handle adding new expenses."""
    if request.method == "POST":
        cleaned_data, error = validate_expense_form(request.form)
        if error:
            flash(error, "error")
        else:
            save_expense(
                cleaned_data["amount"],
                cleaned_data["category"],
                cleaned_data["date"],
                cleaned_data["description"],
            )
            flash("Expense added successfully.", "success")
        return redirect(url_for("expenses"))

    return render_template("expenses.html", expenses=load_expenses())


@app.post("/expenses/delete/<int:index>")
def remove_expense(index):
    """Delete a selected expense row."""
    if delete_expense(index):
        flash("Expense deleted successfully.", "success")
    else:
        flash("Expense not found.", "error")
    return redirect(url_for("expenses"))


@app.route("/budget", methods=["GET", "POST"])
def budget():
    """Show and update the monthly budget."""
    if request.method == "POST":
        budget_amount, error = validate_budget_form(request.form)
        if error:
            flash(error, "error")
        else:
            save_budget(budget_amount)
            flash("Budget saved successfully.", "success")
        return redirect(url_for("budget"))

    analysis = get_monthly_analysis_data()
    return render_template("budget.html", current_budget=load_budget(), analysis=analysis)


@app.route("/analysis")
def analysis():
    """Show full financial analysis details."""
    analysis_data = get_monthly_analysis_data()
    chart_data = get_monthly_chart_data()
    return render_template(
        "analysis.html",
        analysis=analysis_data,
        chart_data=chart_data,
    )


@app.route("/monthly-summary")
def monthly_summary():
    """Show month-wise spending compared with the monthly budget."""
    monthly_summary_data = get_monthly_budget_summary()
    chart_data = get_chart_data()
    return render_template(
        "monthly_summary.html",
        monthly_summary=monthly_summary_data,
        budget=load_budget(),
        chart_data=chart_data,
    )


if __name__ == "__main__":
    app.run(debug=True)
