from finance import FinanceTracker
from datetime import datetime
from colorama import Fore, Style, init

# Initialize colorama (works on Windows)
init(autoreset=True)

tracker = FinanceTracker()

def get_valid_date():
    while True:
        date_input = input(Fore.CYAN + "Date (YYYY-MM-DD): " + Style.RESET_ALL)
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
            return date_input
        except ValueError:
            print(Fore.RED + "❌ Invalid date format! Please use YYYY-MM-DD.")

def get_valid_amount():
    while True:
        try:
            amount = float(input(Fore.CYAN + "Amount: " + Style.RESET_ALL))
            if amount < 0:
                print(Fore.RED + "❌ Amount cannot be negative.")
            else:
                return amount
        except ValueError:
            print(Fore.RED + "❌ Please enter a valid number.")

def get_valid_type():
    while True:
        type_ = input(Fore.CYAN + "Type (income/expense): " + Style.RESET_ALL).strip().lower()
        if type_ in ["income", "expense"]:
            return type_
        print(Fore.RED + "❌ Type must be either 'income' or 'expense'.")

while True:
    print(Fore.YELLOW + "\n=== Personal Finance Tracker ===" + Style.RESET_ALL)
    print(Fore.BLUE + "1. Add Transaction")
    print("2. View Summary")
    print("3. View Spending Chart")
    print("4. View Balance Only")
    print("5. Exit" + Style.RESET_ALL)

    choice = input(Fore.CYAN + "Enter choice (1-5): " + Style.RESET_ALL)

    if choice == "1":
        date = get_valid_date()
        description = input(Fore.CYAN + "Description: " + Style.RESET_ALL)
        category = input(Fore.CYAN + "Category: " + Style.RESET_ALL)
        type_ = get_valid_type()
        amount = get_valid_amount()
        tracker.add_transaction(date, description, category, type_, amount)
        print(Fore.GREEN + "✅ Transaction added successfully!")

    elif choice == "2":
        print(Fore.YELLOW + "\n📊 Transaction Summary:\n" + Style.RESET_ALL)
        tracker.view_summary()

    elif choice == "3":
        print(Fore.YELLOW + "\n🧁 Generating spending chart..." + Style.RESET_ALL)
        tracker.plot_spending()

    elif choice == "4":
        df = tracker.df
        total_income = df[df["Type"] == "income"]["Amount"].sum()
        total_expense = df[df["Type"] == "expense"]["Amount"].sum()
        balance = total_income - total_expense
        print(Fore.GREEN + f"\n🏦 Current Balance: ${balance:.2f}" + Style.RESET_ALL)

    elif choice == "5":
        print(Fore.MAGENTA + "👋 Goodbye! Stay on top of your finances." + Style.RESET_ALL)
        break

    else:
        print(Fore.RED + "❌ Invalid choice. Try again." + Style.RESET_ALL)
