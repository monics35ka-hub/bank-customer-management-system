
from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
DATABASE = 'bank.db'

def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS customers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    account_number TEXT NOT NULL,
                    balance REAL NOT NULL
                )""")
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT * FROM customers")
    customers = c.fetchall()
    conn.close()
    return render_template('index.html', customers=customers)

@app.route('/add', methods=['POST'])
def add_customer():
    name = request.form['name']
    email = request.form['email']
    account_number = request.form['account_number']
    balance = request.form['balance']

    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("INSERT INTO customers (name, email, account_number, balance) VALUES (?, ?, ?, ?)",
              (name, email, account_number, balance))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete_customer(id):
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("DELETE FROM customers WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_customer(id):
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        account_number = request.form['account_number']
        balance = request.form['balance']

        c.execute("""UPDATE customers 
                     SET name=?, email=?, account_number=?, balance=? 
                     WHERE id=?""",
                  (name, email, account_number, balance, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    c.execute("SELECT * FROM customers WHERE id=?", (id,))
    customer = c.fetchone()
    conn.close()
    return render_template('update.html', customer=customer)

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
