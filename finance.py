import pandas as pd
from tabulate import tabulate
import matplotlib.pyplot as plt
from pathlib import Path


class FinanceTracker:
    def __init__(self, data_file="data/finance_data.csv"):
        self.data_file = Path(data_file)
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        if not self.data_file.exists():
            df = pd.DataFrame(columns=["Date", "Description", "Category", "Type", "Amount"])
            df.to_csv(self.data_file, index=False)
        self.df = pd.read_csv(self.data_file)

    def add_transaction(self, date, description, category, type_, amount):
        new_row = pd.DataFrame({
            "Date": [date],
            "Description": [description],
            "Category": [category],
            "Type": [type_.lower()],
            "Amount": [amount]
        })
        self.df = pd.concat([self.df, new_row.dropna(axis=1, how="all")], ignore_index=True)
        self.df.to_csv(self.data_file, index=False)
        print("✅ Transaction added successfully!")

    def view_summary(self):
        print(tabulate(self.df, headers="keys", tablefmt="psql"))
        total_income = self.df[self.df["Type"] == "income"]["Amount"].sum()
        total_expense = self.df[self.df["Type"] == "expense"]["Amount"].sum()
        balance = total_income - total_expense
        print(f"\n💰 Total Income: ${total_income:.2f}")
        print(f"💸 Total Expense: ${total_expense:.2f}")
        print(f"🏦 Balance: ${balance:.2f}")

    def plot_spending(self):
        expenses = self.df[self.df["Type"] == "expense"]
        if expenses.empty:
            print("No expenses to display.")
            return
        category_totals = expenses.groupby("Category")["Amount"].sum()
        category_totals.plot(kind="pie", autopct="%1.1f%%", figsize=(6, 6))
        plt.title("Expense Breakdown by Category")
        plt.ylabel("")
        plt.show()
