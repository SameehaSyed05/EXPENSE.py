import customtkinter as ctk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense():
    category = category_entry.get()
    amount = amount_entry.get()
    note = note_entry.get()

    if not category or not amount:
        messagebox.showerror("Error", "Category and Amount are required!")
        return
    
    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number!")
        return

    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    expenses.append({
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    })
    save_expenses(expenses)
    update_table()
    clear_fields()
    messagebox.showinfo("Success", "Expense added successfully!")

def update_table():
    for row in tree.get_children():
        tree.delete(row)
    for exp in expenses:
        tree.insert("", "end", values=(exp["date"], exp["category"], exp["amount"], exp["note"]))
    update_total()

def clear_fields():
    category_entry.delete(0, "end")
    amount_entry.delete(0, "end")
    note_entry.delete(0, "end")

def update_total():
    total = sum(exp["amount"] for exp in expenses)
    total_label.configure(text=f"Total Expenses: ₹{total}")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("Expense Tracker App")
root.geometry("800x550")

frame = ctk.CTkFrame(root, corner_radius=10)
frame.pack(fill="x", pady=10, padx=10)

ctk.CTkLabel(frame, text="Category:").grid(row=0, column=0, padx=5, pady=5)
category_entry = ctk.CTkEntry(frame, width=140)
category_entry.grid(row=0, column=1, padx=5, pady=5)

ctk.CTkLabel(frame, text="Amount:").grid(row=0, column=2, padx=5, pady=5)
amount_entry = ctk.CTkEntry(frame, width=100)
amount_entry.grid(row=0, column=3, padx=5, pady=5)

ctk.CTkLabel(frame, text="Note:").grid(row=0, column=4, padx=5, pady=5)
note_entry = ctk.CTkEntry(frame, width=180)
note_entry.grid(row=0, column=5, padx=5, pady=5)

add_btn = ctk.CTkButton(frame, text="Add Expense", command=add_expense, fg_color="green")
add_btn.grid(row=0, column=6, padx=10, pady=5)

table_frame = ctk.CTkFrame(root, corner_radius=10)
table_frame.pack(fill="both", expand=True, padx=10, pady=10)

columns = ("Date", "Category", "Amount", "Note")
tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=150)
tree.pack(fill="both", expand=True)

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", background="#2b2b2b", foreground="white", rowheight=25, fieldbackground="#2b2b2b")
style.map("Treeview", background=[("selected", "#1f538d")])

total_label = ctk.CTkLabel(root, text="Total Expenses: ₹0", font=("Arial", 15, "bold"))
total_label.pack(pady=10)

expenses = load_expenses()
update_table()

root.mainloop()
