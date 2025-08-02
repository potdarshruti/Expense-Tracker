import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import datetime
import tkcalendar
class Expense:
    def __init__(self, name, category, amount) -> None:
        self.name = name
        self.category = category
        self.amount = amount

    def __repr__(self):
        return f"<Expense: {self.name}, {self.category}, {self.amount:.2f} >"

class ExpenseTrackerApp:
    def __init__(self, master):
        self.master = master
        master.title("Expense Tracker")
        master.geometry("480x800")

        # Header
        self.header_label = tk.Label(master, text="Expense Tracker", font=("Arial", 30, "bold"), pady=15, bg="#3E9AB8", fg="white")
        self.header_label.pack(fill=tk.X)

        # Frame for the input fields
        self.input_frame = tk.Frame(master, bg="#D7E9F7")
        self.input_frame.pack(pady=5, padx=15, fill=tk.BOTH, expand=True)

        # Expense Date
        self.expense_date_label = tk.Label(self.input_frame, text="Expense Date:", font=("Arial", 14), bg="#D7E9F7")
        self.expense_date_label.grid(row=0, column=0, padx=5, pady=3)

        self.expense_date_entry = tkcalendar.DateEntry(self.input_frame, font=("Arial", 14), bg="white", bd=2, relief=tk.SOLID)
        self.expense_date_entry.grid(row=0, column=1, padx=5, pady=3, ipadx=15)

        # Expense Name
        self.expense_name_label = tk.Label(self.input_frame, text="Expense Name:", font=("Arial", 14), bg="#D7E9F7")
        self.expense_name_label.grid(row=1, column=0, padx=5, pady=3)

        self.expense_name_entry = tk.Entry(self.input_frame, font=("Arial", 14), bg="white", bd=2, relief=tk.SOLID)
        self.expense_name_entry.grid(row=1, column=1, padx=5, pady=3, ipadx=15)

        # Expense Amount
        self.expense_amount_label = tk.Label(self.input_frame, text="Expense Amount :", font=("Arial", 14), bg="#D7E9F7")
        self.expense_amount_label.grid(row=2, column=0, padx=5, pady=3)

        self.expense_amount_entry = tk.Entry(self.input_frame, font=("Arial", 14), bg="white", bd=2, relief=tk.SOLID)
        self.expense_amount_entry.grid(row=2, column=1, padx=5, pady=3, ipadx=15)

        # Expense Category
        self.expense_category_label = tk.Label(self.input_frame, text="Expense Category:", font=("Arial", 14), bg="#D7E9F7")
        self.expense_category_label.grid(row=3, column=0, padx=5, pady=3)

        self.expense_category_var = tk.StringVar(master)
        self.expense_category_var.set("Food")
        self.expense_category_option = tk.OptionMenu(self.input_frame, self.expense_category_var, "Food", "Home", "Work", "Fun", "Misc")
        self.expense_category_option.config(font=("Arial", 12), width=10)
        self.expense_category_option.grid(row=3, column=1, padx=5, pady=3)

        
        # Submit Button
        self.submit_button = tk.Button(master, text="Submit", command=self.submit_expense, font=("Arial", 14), bg="#3E9AB8", fg="white", bd=2, relief=tk.SOLID)
        self.submit_button.pack(pady=15, ipadx=5, ipady=3)

        # Frame for displaying expenses
        self.expense_frame = tk.Frame(master)
        self.expense_frame.pack(fill=tk.BOTH, expand=True)

        # Expense Listbox
        self.expense_listbox = tk.Listbox(self.expense_frame, font=("Arial", 12), width=70, height=15)
        self.expense_listbox.pack(padx=15, pady=5, fill=tk.BOTH, expand=True)

        # Populate expense listbox with data from CSV
        self.populate_expenses()


    def submit_expense(self):
        try:
            expense_name = self.expense_name_entry.get()
            expense_amount = float(self.expense_amount_entry.get())
            expense_category = self.expense_category_var.get()
            expense_date = self.expense_date_entry.get()

            new_expense = Expense(name=expense_name, category=expense_category, amount=expense_amount)
            save_expense_to_file(new_expense, "expenses.csv", expense_date)

            messagebox.showinfo("Success", "Expense saved successfully!")
            self.expense_name_entry.delete(0, tk.END)
            self.expense_amount_entry.delete(0, tk.END)
            self.expense_date_entry.set_date(datetime.date.today())  # Reset calendar to today's date

            # Refresh expense listbox
            self.populate_expenses()
        except ValueError:
            messagebox.showerror("Error", "Please enter Expense name and amount")

    def populate_expenses(self):
        # Clear existing data
        self.expense_listbox.delete(0, tk.END)

        # Initialize total spent
        total_spent = 0

        # Read data from CSV and populate the listbox
        try:
            with open("expenses.csv", "r", encoding='utf-8') as f:
                lines = f.readlines()
                for line in lines:
                    expense_name, expense_amount, expense_category, expense_date = line.strip().split(",")
                    total_spent += float(expense_amount)
                    remaining_budget = self.calculate_remaining_budget(total_spent)
                    self.expense_listbox.insert(tk.END, f"{expense_name} - {expense_amount} ({expense_category}) - {expense_date} - Remaining Budget: {remaining_budget:.2f}")
        except FileNotFoundError:
            # If the file doesn't exist, create it
            with open("expenses.csv", "w", encoding='utf-8') as f:
                f.write("")

    def calculate_remaining_budget(self, total_spent):
        budget = 30000  # Assuming the budget is 30000
        remaining_budget = budget - total_spent
        return remaining_budget

def save_expense_to_file(expense: Expense, expense_file_path, expense_date):
    with open(expense_file_path, "a", encoding='utf-8') as f:
        f.write(f"{expense.name},{expense.amount},{expense.category},{expense_date}\n")

def main():
    print(f"🎯 Running Expense Tracker!")
    # Start GUI
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()

