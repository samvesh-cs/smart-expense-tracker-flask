import tkinter as tk
from tkinter import ttk
from data import save_expense
from data import load_expenses
from tkcalendar import DateEntry

root = tk.Tk()
root.title("Smart Student Finance System")
root.geometry("500x500")
root.configure(bg="#f5f5f5")

title = tk.Label(
    root,
    text="Smart Finance System",
    font=("Arial",18,"bold"),
    bg="#f5f5f5"
)
title.pack(pady=20)

def add_expense():
    add_window = tk.Toplevel(root)  
    add_window.title("Add Expense")
    add_window.geometry("300x300")

    # Amount
    tk.Label(add_window, text="Amount").pack()
    amount_entry = tk.Entry(add_window)
    amount_entry.pack()

    # Category (DROPDOWN 🔥)
    tk.Label(add_window, text="Category").pack()

    category_dropdown = ttk.Combobox(
        add_window,
        values=["Food", "Travel", "Shopping", "Bills", "Others"]
    )
    category_dropdown.pack()

    # Date
    tk.Label(add_window, text="Date").pack()
    date_entry = DateEntry(
        add_window,
        width=20,
        background="darkblue",
        foreground="white",
        borderwidth=2
    )
    date_entry.pack()
    

    # Description
    tk.Label(add_window, text="Description").pack()
    desc_entry = tk.Entry(add_window)
    desc_entry.pack()

    # Save button
    def save():
        amount = amount_entry.get()
        category = category_dropdown.get()
        date = date_entry.get()
        desc = desc_entry.get()

        save_expense(amount, category, date, desc)   # save to file

        print("Expense Saved")

        add_window.destroy()   # closes window after saving

    tk.Button(add_window, text="Save", command=save).pack(pady=10)

def view_expenses():
    view_window = tk.Toplevel(root)
    view_window.title("View Expenses")
    view_window.geometry("600x400")

    # Frame for table + scrollbar
    table_frame = tk.Frame(view_window)
    table_frame.pack(fill="both", expand=True)

    # Columns
    columns = ("Amount", "Category", "Date", "Description")

    tree = ttk.Treeview(table_frame, columns=columns, show="headings")

    # Headings
    tree.heading("Amount", text="Amount")
    tree.heading("Category", text="Category")
    tree.heading("Date", text="Date")
    tree.heading("Description", text="Description")

    # Column width
    tree.column("Amount", width=100, anchor="center")
    tree.column("Category", width=120, anchor="center")
    tree.column("Date", width=120, anchor="center")
    tree.column("Description", width=200, anchor="w")

    # Scrollbar
    scrollbar = tk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    tree.pack(fill="both", expand=True)

    # Load data
    expenses = load_expenses()

    for expense in expenses:
        # Format amount with ₹ symbol
        try:
            amount = f"₹{float(expense[0]):.2f}"
        except:
            amount = expense[0]  # fallback if error

        category = expense[1]
        date = expense[2]
        desc = expense[3]

        tree.insert("", tk.END, values=(amount, category, date, desc))

frame = tk.Frame(root,bg="#f5f5f5")
frame.pack()

btn_style = {
    "font": ("Arial", 12),
    "width": 20,
    "bg": "#4CAF50",
    "fg": "white"
}

add_btn = tk.Button(frame,text="Add Expense",command=add_expense,**btn_style)
add_btn.pack(pady=10)

view_btn = tk.Button(frame,text="View Expenses",command=view_expenses,**btn_style)
view_btn.pack(pady=10)

# split_btn = tk.Button(frame,text="Split Expenses",command=dummy,**btn_style)
# split_btn.pack(pady=10)

# exit_btn = tk.Button(frame,text="Exit",command=root.quit,**btn_style)
# exit_btn.pack(pady=10)

root.mainloop()
