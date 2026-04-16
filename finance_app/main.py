import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import matplotlib.pyplot as plt

from data import *
from logic import *

BG_DARK    = "#0D1117"   # deepest background — almost black navy
BG_CARD    = "#161B22"   # card/panel background — slightly lighter navy
BG_INPUT   = "#21262D"   # input field background
ACCENT     = "#F0B429"   # gold/amber — the main accent colour
ACCENT_DIM = "#9E7A1A"   # darker gold for hover states
TEXT_PRI   = "#E6EDF3"   # primary text — near white
TEXT_SEC   = "#8B949E"   # secondary text — muted grey
BORDER     = "#30363D"   # border lines — subtle dark grey
SUCCESS    = "#3FB950"   # green — within budget
WARNING    = "#D29922"   # amber — near limit
DANGER     = "#F85149"   # red — exceeded / delete

def make_separator(parent):
    tk.Frame(parent, bg="#2C2C2C", height=1).pack(fill="x", pady=8)
    
root = tk.Tk()
root.title("Smart Finance System")
root.geometry("520x680")
root.configure(bg=BG_DARK)

top_bar = tk.Frame(root, bg=ACCENT, height=74)
top_bar.pack(fill="x")
top_bar.pack_propagate(False)

tk.Label(
    top_bar,
    text="SMART FINANCE SYSTEM",
    font=("Courier", 26, "bold"),
    bg=ACCENT,
    fg=BG_DARK
).pack(expand=True)


frame = tk.Frame(root, bg=BORDER, height=1)
frame.pack(fill="x", padx=30, pady=4)

btn_outer = tk.Frame(root, bg=ACCENT, padx=2, pady=2)
btn_outer.pack(pady=16, padx=40, fill="x")

btn_card = tk.Frame(btn_outer, bg=BG_CARD, padx=20, pady=20)
btn_card.pack(fill="both", expand=True)


def add_expense():
    win = tk.Toplevel(root)
    win.title("Add Expense")
    win.geometry("320x400")
    win.configure(bg="#121212")

    tk.Label(win, text="Amount",font=("Courier", 12), bg="#121212", fg="#FFFFFF").grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
    amount_entry = tk.Entry(win, relief="flat")
    amount_entry.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

    tk.Label(win, text="Category", font=("Courier", 12), bg="#121212", fg="#FFFFFF").grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
    category_dropdown = ttk.Combobox(
        win,
        state="readonly",
        values=["Food", "Travel", "Shopping", "Bills", "Others"]
    )
    category_dropdown.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

    tk.Label(win, text="Custom Category", font=("Courier", 12), bg="#121212", fg="#FFFFFF").grid(row=2, column=0, padx=10, pady=10, sticky="nsew")
    custom_entry = tk.Entry(win, relief="flat")
    custom_entry.grid(row=2, column=1, padx=10, pady=10, sticky="nsew")

    tk.Label(win, text="Date", font=("Courier", 12), bg="#121212", fg="#FFFFFF").grid(row=3, column=0, padx=10, pady=10, sticky="nsew")
    date_entry = DateEntry(win)
    date_entry.grid(row=3, column=1, padx=10, pady=10, sticky="nsew")

    tk.Label(win, text="Description", font=("Courier", 12), bg="#121212", fg="#FFFFFF").grid(row=4, column=0, padx=10, pady=10, sticky="nsew")
    desc_entry = tk.Entry(win, relief="flat")
    desc_entry.grid(row=4, column=1, padx=10, pady=10, sticky="nsew")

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

    tk.Button(win, text="Save", command=save, width=15,height=2, bg="#1E1E1E", fg="#FFFFFF", activebackground="#2C2C2C", activeforeground="#FFFFFF", relief="flat").grid(row=5, column=0, columnspan=2, pady=10)


# ---------------- VIEW EXPENSES ----------------
def view_expenses():
    win = tk.Toplevel(root)
    win.geometry("600x400")
    win.configure(bg=BG_DARK)

    frame = tk.Frame(win, bg=BG_DARK)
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

    tk.Button(win, text="Delete Selected", command=delete_selected,font=("Courier", 12, "bold"),bg=DANGER, fg="white",relief= "flat",height= 2,width= 30).pack(pady=10)


# ---------------- CLEAR DATA ----------------
def clear_all():
    if messagebox.askyesno("Confirm", "Delete all data?"):
        clear_expenses()
        messagebox.showinfo("Done", "All data cleared")


# ---------------- ANALYSIS ----------------
def show_analysis():
    win = tk.Toplevel(root)
    win.geometry("450x450")
    win.configure(bg=BG_DARK)

    total = calculate_total()
    categories = category_wise()
    budget = load_budget()
    alert = budget_alert(total)

    percent = (total / budget * 100) if budget else 0
    remaining = budget - total if budget else 0
    highest = highest_category(categories)

    tk.Label(win, text="Expense Analysis", font=("Courier", 20, "bold"), bg=BG_DARK, fg="#FFFFFF").pack(pady=10)    

    tk.Label(win, text=f"Total Spending: ₹{total:.2f}",font=("Courier", 12), bg=BG_DARK, fg="#FFFFFF").pack()
    tk.Label(win, text=f"Budget Used: {percent:.1f}%",font=("Courier", 12), bg=BG_DARK, fg="#FFFFFF").pack()

    if highest:
        tk.Label(win, text=f"Highest Spending: {highest}",font=("Courier", 12), bg=BG_DARK, fg="#FFFFFF").pack()

    make_separator(win)

    tk.Label(win, text="Category Breakdown:", font=("Courier", 14, "bold"), fg="#03DAC6", bg=BG_DARK).pack(pady=10)

    for c, a in categories.items():
        tk.Label(win, text=f"{c}: ₹{a:.2f}",font=("Courier", 12), bg=BG_DARK, fg="#FFFFFF").pack()

    make_separator(win)

    tk.Label(win, text="Budget Status:", font=("Courier", 14, "bold"), fg="#03DAC6", bg=BG_DARK).pack(pady=10)

    if "⚠ Budget Exceeded!" in alert:
        alert_colour = "#F85149" 
    elif "⚠ Warning: Near Budget Limit" in alert:
        alert_colour = "#D29922"
    else:
        alert_colour = "#3FB950"

    tk.Label(win, text=alert,font=("Courier", 12,"bold"), fg=alert_colour, bg=BG_DARK).pack()

    if budget:
        tk.Label(win, text=f"Remaining: ₹{remaining:.2f}",font=("Courier", 12), bg=BG_DARK, fg="#FFFFFF").pack()


# ---------------- BUDGET ----------------
def set_budget():
    win = tk.Toplevel(root)
    win.geometry("350x200")
    win.configure(bg=BG_DARK)

    tk.Label(win, text="Enter Budget",font=("Courier", 12), bg=BG_DARK, fg="#FFFFFF").grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
    entry = tk.Entry(win, bg="#1E1E1E", fg="#FFFFFF", insertbackground="#FFFFFF", relief="flat")
    entry.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

    def save():
        try:
            save_budget(float(entry.get()))
            messagebox.showinfo("Saved", "Budget saved")
            win.destroy()
        except:
            messagebox.showerror("Error", "Invalid input")

    tk.Button(win, text="Save", command=save,width=15,height=2, bg="#1E1E1E", fg="#FFFFFF", activebackground="#2C2C2C", activeforeground="#FFFFFF", relief="flat").grid(row=1, column=0, columnspan=2, pady=10)


# ---------------- GRAPHS ----------------
def show_graphs():
    cat = category_wise()

    if not cat:
        messagebox.showerror("Error", "No data")
        return

    names = list(cat.keys())
    values = list(cat.values())
    plt.style.use("dark_background")
    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.bar(names, values)
    plt.title("Spending", fontsize=14)

    plt.subplot(1, 2, 2)
    plt.pie(values, labels=names, autopct="%1.1f%%",colors=plt.cm.Set2.colors)
    plt.title("Distribution", fontsize=14)

    plt.tight_layout()
    plt.show()

# btn_style = {"font": ("Courier", 12), "height": 22, "width": 10, "padx": 10, "pady": 10, "relief": "flat", "bg": "#1E1E1E",
#              "fg": "#FFFFFF", "activebackground": "#2C2C2C", "activeforeground": "#FFFFFF"}
btn_style = {"bg": ACCENT,
        "fg": BG_DARK,
        "activebackground": ACCENT_DIM,       # colour when button is being clicked
        "activeforeground": BG_DARK,
        "relief": "flat",
        "bd": 0,
        "height": 2,
        "width": 30,
        "font": ("Courier", 12, "bold")}

# ---------------- BUTTONS ----------------
tk.Button(btn_card, text="ADD EXPENSE", command=add_expense, **btn_style).pack(pady=5)
tk.Button(btn_card, text="VIEW EXPENSES", command=view_expenses, **btn_style).pack(pady=5)
tk.Button(btn_card, text="SET BUDGET", command=set_budget, **btn_style).pack(pady=5)
tk.Button(btn_card, text="SHOW ANALYSIS", command=show_analysis, **btn_style).pack(pady=5)
tk.Button(btn_card, text="SHOW GRAPHS", command=show_graphs, **btn_style).pack(pady=5)

tk.Frame(btn_card, bg=BORDER, height=1).pack(fill="x", pady=8)

# clear
tk.Button(btn_card, text="CLEAR ALL DATA", command=clear_all,font=("Courier", 12, "bold"),bg=DANGER, fg="white",relief= "flat",height= 2,width= 30).pack(pady=5)
# exit
tk.Button(btn_card, text="EXIT", command=root.quit,font=("Courier", 12, "bold"),bg=BG_INPUT, fg=TEXT_SEC,relief= "flat",height= 2,width= 30).pack(pady=5)

root.mainloop()