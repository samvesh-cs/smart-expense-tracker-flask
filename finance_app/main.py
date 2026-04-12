import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import matplotlib.pyplot as plt

from data import *
from logic import *

def make_separator(parent):
    tk.Frame(parent, bg="lightgray", height=1).pack(fill="x", pady=8)
    
root = tk.Tk()
root.title("Smart Finance System")
root.geometry("520x550")
root.configure(bg="#f5f5f5")

tk.Label(root, text="Smart Finance System",
         font=("Courier", 18, "bold"),
         bg="#f5f5f5").pack(pady=20)

frame = tk.Frame(root, bg="#f5f5f5")
frame.pack()

btn_style = {"font": ("Courier", 12), "width": 22, "bg": "#4CAF50", "fg": "white"}


# ---------------- ADD EXPENSE ----------------
def add_expense():
    win = tk.Toplevel(root)
    win.title("Add Expense")
    win.geometry("320x400")

    tk.Label(win, text="Amount").pack()
    amount_entry = tk.Entry(win)
    amount_entry.pack()

    tk.Label(win, text="Category").pack()
    category_dropdown = ttk.Combobox(
        win,
        values=["Food", "Travel", "Shopping", "Bills", "Others"]
    )
    category_dropdown.pack()

    custom_entry = tk.Entry(win)
    custom_entry.pack()
    custom_entry.insert(0, "Enter custom category")

    tk.Label(win, text="Date").pack()
    date_entry = DateEntry(win)
    date_entry.pack()

    tk.Label(win, text="Description").pack()
    desc_entry = tk.Entry(win)
    desc_entry.pack()

    def save():
        amount = amount_entry.get()
        category = category_dropdown.get()
        custom = custom_entry.get()
        date = date_entry.get()
        desc = desc_entry.get()

        if not amount or not category:
            messagebox.showerror("Error", "All fields required")
            return

        try:
            amount = float(amount)
        except:
            messagebox.showerror("Error", "Invalid amount")
            return

        if category == "Others":
            category = custom

        save_expense(amount, category, date, desc)
        messagebox.showinfo("Success", "Expense Added!")
        win.destroy()

    tk.Button(win, text="Save", command=save).pack(pady=10)


# ---------------- VIEW EXPENSES ----------------
def view_expenses():
    win = tk.Toplevel(root)
    win.geometry("600x400")

    frame = tk.Frame(win)
    frame.pack(fill="both", expand=True)

    tree = ttk.Treeview(frame, columns=("A", "B", "C", "D"), show="headings")
    for col, name in zip(("A", "B", "C", "D"), ["Amount", "Category", "Date", "Desc"]):
        tree.heading(col, text=name)

    scrollbar = tk.Scrollbar(frame, command=tree.yview)
    tree.configure(yscroll=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    tree.pack(fill="both", expand=True)

    for exp in load_expenses():
        try:
            amt = f"₹{float(exp[0]):.2f}"
        except:
            amt = exp[0]

        tree.insert("", tk.END, values=(amt, exp[1], exp[2], exp[3]))

    # DELETE BUTTON
    def delete_selected():
        selected = tree.selection()
        if not selected:
            return

        index = tree.index(selected[0])
        data = load_expenses()
        data.pop(index)
        overwrite_expenses(data)

        tree.delete(selected[0])
        messagebox.showinfo("Deleted", "Expense removed")

    tk.Button(win, text="Delete Selected", command=delete_selected).pack(pady=5)


# ---------------- CLEAR DATA ----------------
def clear_all():
    if messagebox.askyesno("Confirm", "Delete all data?"):
        clear_expenses()
        messagebox.showinfo("Done", "All data cleared")


# ---------------- ANALYSIS ----------------
def show_analysis():
    win = tk.Toplevel(root)
    win.geometry("450x450")

    total = calculate_total()
    categories = category_wise()
    budget = load_budget()
    alert = budget_alert(total)

    percent = (total / budget * 100) if budget else 0
    remaining = budget - total if budget else 0
    highest = highest_category(categories)

    tk.Label(win, text="Expense Analysis", font=("Courier", 20, "bold"), bg="white").pack(pady=10)    

    tk.Label(win, text=f"Total Spending: ₹{total:.2f}",font=("Courier", 12)).pack()
    tk.Label(win, text=f"Budget Used: {percent:.1f}%",font=("Courier", 12)).pack()

    if highest:
        tk.Label(win, text=f"Highest Spending: {highest}",font=("Courier", 12)).pack()

    make_separator(win)

    tk.Label(win, text="Category Breakdown:", font=("Courier", 14, "bold"), fg="blue", bg="white").pack(pady=10)

    for c, a in categories.items():
        tk.Label(win, text=f"{c}: ₹{a:.2f}",font=("Courier", 12)).pack()

    make_separator(win)

    tk.Label(win, text="Budget Status:", font=("Courier", 14, "bold"), fg="blue", bg="white").pack(pady=10)

    if "⚠ Budget Exceeded!" in alert:
        alert_colour = "#F85149" 
    elif "⚠ Warning: Near Budget Limit" in alert:
        alert_colour = "#D29922"
    else:
        alert_colour = "#3FB950"

    tk.Label(win, text=alert,font=("Courier", 12,"bold"), fg=alert_colour).pack()

    if budget:
        tk.Label(win, text=f"Remaining: ₹{remaining:.2f}",font=("Courier", 12)).pack()


# ---------------- BUDGET ----------------
def set_budget():
    win = tk.Toplevel(root)
    win.geometry("350x200")

    entry = tk.Entry(win)
    entry.pack(pady=10)

    def save():
        try:
            save_budget(float(entry.get()))
            messagebox.showinfo("Saved", "Budget saved")
            win.destroy()
        except:
            messagebox.showerror("Error", "Invalid input")

    tk.Button(win, text="Save", command=save).pack()


# ---------------- GRAPHS ----------------
def show_graphs():
    cat = category_wise()

    if not cat:
        messagebox.showerror("Error", "No data")
        return

    names = list(cat.keys())
    values = list(cat.values())

    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.bar(names, values)
    plt.title("Spending")

    plt.subplot(1, 2, 2)
    plt.pie(values, labels=names, autopct="%1.1f%%")
    plt.title("Distribution")

    plt.tight_layout()
    plt.show()


# ---------------- BUTTONS ----------------
tk.Button(frame, text="ADD EXPENSE", command=add_expense, **btn_style).pack(pady=5)
tk.Button(frame, text="VIEW EXPENSES", command=view_expenses, **btn_style).pack(pady=5)
tk.Button(frame, text="SET BUDGET", command=set_budget, **btn_style).pack(pady=5)
tk.Button(frame, text="SHOW ANALYSIS", command=show_analysis, **btn_style).pack(pady=5)
tk.Button(frame, text="SHOW GRAPHS", command=show_graphs, **btn_style).pack(pady=5)
tk.Button(frame, text="CLEAR ALL DATA", command=clear_all, **btn_style).pack(pady=5)
tk.Button(frame, text="EXIT", command=root.quit, **btn_style).pack(pady=5)

root.mainloop()