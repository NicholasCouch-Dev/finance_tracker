from flask import Flask, render_template, request, redirect, url_for, jsonify
from finance import FinanceTracker

app = Flask(__name__, template_folder="templates", static_folder="static")
tracker = FinanceTracker()

@app.route('/')
def home():
    transactions = tracker.df.to_dict('records')

    total_income = tracker.df[tracker.df["Type"].str.lower() == "income"]["Amount"].sum()
    total_expense = tracker.df[tracker.df["Type"].str.lower() == "expense"]["Amount"].sum()
    balance = total_income - total_expense

    return render_template(
        'index.html',
        transactions=transactions,
        total_income=total_income,
        total_expense=total_expense,
        balance=balance
    )

@app.route('/add', methods=['GET', 'POST'])
def add_transaction():
    if request.method == 'POST':
        date = request.form['date']
        description = request.form['description']
        category = request.form['category']
        type_ = request.form['type']
        amount = float(request.form['amount'])
        tracker.add_transaction(date, description, category, type_, amount)
        return redirect(url_for('home'))
    return render_template('add.html')

@app.route('/chart-data/income')
def chart_data_income():
    income = tracker.df[tracker.df["Type"].str.lower() == "income"]
    grouped = income.groupby("Category")["Amount"].sum()
    return jsonify({
        "labels": list(grouped.index),
        "data": list(grouped.values)
    })


@app.route('/chart-data/expense')
def chart_data_expense():
    expenses = tracker.df[tracker.df["Type"].str.lower() == "expense"]
    grouped = expenses.groupby("Category")["Amount"].sum()
    return jsonify({
        "labels": list(grouped.index),
        "data": list(grouped.values)
    })

@app.route('/chart-data/summary')
def chart_data_summary():
    total_income = tracker.df[tracker.df["Type"].str.lower() == "income"]["Amount"].sum()
    total_expense = tracker.df[tracker.df["Type"].str.lower() == "expense"]["Amount"].sum()

    return jsonify({
        "labels": ["Income", "Expense"],
        "data": [total_income, total_expense]
    })



if __name__ == '__main__':
    app.run(debug=True)
