from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "expense_tracker_secret"

DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")

CATEGORIES = ["Food", "Transport", "Books", "Entertainment", "Clothing", "Health", "Other"]

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            amount   REAL    NOT NULL,
            category TEXT    NOT NULL,
            date     TEXT    NOT NULL,
            note     TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def index():
    category_filter = request.args.get("category", "")
    month_filter    = request.args.get("month", "")

    conn = get_db()

    query  = "SELECT * FROM expenses WHERE 1=1"
    params = []

    if category_filter:
        query += " AND category = ?"
        params.append(category_filter)

    if month_filter:
        query += " AND strftime('%Y-%m', date) = ?"
        params.append(month_filter)

    query += " ORDER BY date DESC"
    expenses = conn.execute(query, params).fetchall()

    # Category totals (respects month filter)
    cat_query  = "SELECT category, SUM(amount) as total FROM expenses WHERE 1=1"
    cat_params = []
    if month_filter:
        cat_query += " AND strftime('%Y-%m', date) = ?"
        cat_params.append(month_filter)
    cat_query += " GROUP BY category ORDER BY total DESC"
    category_totals = conn.execute(cat_query, cat_params).fetchall()

    # Grand total
    tot_query  = "SELECT COALESCE(SUM(amount), 0) as grand_total FROM expenses WHERE 1=1"
    tot_params = []
    if month_filter:
        tot_query += " AND strftime('%Y-%m', date) = ?"
        tot_params.append(month_filter)
    grand_total = conn.execute(tot_query, tot_params).fetchone()["grand_total"]

    # Available months for the month picker
    months = conn.execute(
        "SELECT DISTINCT strftime('%Y-%m', date) as m FROM expenses ORDER BY m DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        expenses=expenses,
        categories=CATEGORIES,
        category_totals=category_totals,
        grand_total=grand_total,
        category_filter=category_filter,
        month_filter=month_filter,
        months=[r["m"] for r in months],
        today=datetime.today().strftime("%Y-%m-%d"),
    )


@app.route("/add", methods=["POST"])
def add_expense():
    amount   = request.form.get("amount", "").strip()
    category = request.form.get("category", "").strip()
    date     = request.form.get("date", "").strip()
    note     = request.form.get("note", "").strip()

    # Validation
    try:
        amount_val = float(amount)
        if amount_val <= 0:
            raise ValueError
    except ValueError:
        flash("Please enter a valid positive amount.", "error")
        return redirect(url_for("index"))

    if category not in CATEGORIES:
        flash("Please select a valid category.", "error")
        return redirect(url_for("index"))

    if not date:
        flash("Please pick a date.", "error")
        return redirect(url_for("index"))

    conn = get_db()
    conn.execute(
        "INSERT INTO expenses (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (round(amount_val, 2), category, date, note),
    )
    conn.commit()
    conn.close()

    flash("Expense added successfully!", "success")
    return redirect(url_for("index"))


@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):
    conn = get_db()
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()
    flash("Expense deleted.", "info")
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_db()
    print("✅  Student Expense Tracker running at http://127.0.0.1:5000")
    app.run(debug=True)
