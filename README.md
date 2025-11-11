# Personal Finance Tracker (Flask + Python)

A simple but polished personal finance dashboard built with **Flask**, **Pandas**, and **Chart.js**.

It lets you:
- Add income and expense transactions
- See a table of all transactions
- View summary cards (total income, total expenses, balance)
- Visualize your data with interactive charts:
  - Income by category
  - Expenses by category
  - Income vs Expense comparison (doughnut chart)

This project is designed as a portfolio piece to demonstrate:
- Backend development with **Flask**
- Data handling and persistence with **Pandas** + CSV
- Frontend visualization with **Chart.js**
- Basic dashboard UI/UX with HTML/CSS

---

## 🔧 Tech Stack

- **Backend:** Python, Flask
- **Data Layer:** Pandas, CSV file storage
- **Frontend:** HTML, CSS, JavaScript, Chart.js (via CDN)
- **Other:** Pathlib for file handling

---

## 📁 Project Structure

```text
finance_tracker/
├── app.py                  # Flask application (routes & API)
├── finance.py              # FinanceTracker class (data logic)
│
├── data/
│   └── finance_data.csv    # Transaction data (auto-created if missing)
│
├── templates/
│   ├── index.html          # Main dashboard (table + charts)
│   └── add.html            # Add transaction form
│
└── static/
    └── style.css           # Styling for dashboard & forms