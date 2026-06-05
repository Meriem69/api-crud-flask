from flask import Flask, render_template, request, redirect, session
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', os.urandom(24))

DB_PATH = 'olist_data.sqlite'

def init_user_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # Table users
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    ''')

    # Table clients
    c.execute('''
        CREATE TABLE IF NOT EXISTS olist_data_cleaned (
            customer_id TEXT PRIMARY KEY,
            customer_unique_id TEXT,
            customer_zip_code_prefix TEXT,
            customer_city TEXT,
            customer_state TEXT
        )
    ''')

    conn.commit()
    conn.close()

@app.route('/register', methods=['GET', 'POST'])
def register():
    init_user_db()

    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
        existing_user = cursor.fetchone()

        if existing_user:
            conn.close()
            return "Cet email est deja utilise. Veuillez en choisir un autre."

        # Hashage du mot de passe
        hashed_password = generate_password_hash(password)
        cursor.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)", (username, email, hashed_password))
        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, password FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        conn.close()

        # Verification du mot de passe hashe
        if user and check_password_hash(user[2], password):
            session['user_id'] = user[0]
            session['username'] = user[1]
            return redirect('/dashboard')
        else:
            return "Identifiants invalides", 401

    return render_template("login.html")

@app.route('/add', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        unique_id = request.form['unique_id']
        zip_code = request.form['zip']
        city = request.form['city']
        state = request.form['state']

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # Generer un customer_id unique
        import uuid
        customer_id = str(uuid.uuid4())

        cursor.execute('''
            INSERT INTO olist_data_cleaned (customer_id, customer_unique_id, customer_zip_code_prefix, customer_city, customer_state)
            VALUES (?, ?, ?, ?, ?)
        ''', (customer_id, unique_id, zip_code, city, state))

        conn.commit()
        conn.close()
        return redirect('/dashboard')

    return render_template('add.html')

@app.route('/')
def home():
    return redirect('/register')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect('/login')

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("""
        SELECT customer_id, customer_unique_id, customer_zip_code_prefix,
               customer_city, customer_state
        FROM olist_data_cleaned
        LIMIT 20
    """)
    data = cursor.fetchall()
    conn.close()

    return render_template("dashboard.html", data=data, username=session['username'])

@app.route('/update/<customer_id>', methods=['POST'])
def update_customer(customer_id):
    unique_id = request.form['unique_id']
    zip_code = request.form['zip']
    city = request.form['city']
    state = request.form['state']

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE olist_data_cleaned
        SET customer_unique_id = ?, customer_zip_code_prefix = ?, customer_city = ?, customer_state = ?
        WHERE customer_id = ?
    ''', (unique_id, zip_code, city, state, customer_id))
    conn.commit()
    conn.close()
    return redirect('/dashboard')

@app.route('/delete/<customer_id>', methods=['POST'])
def delete_customer(customer_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM olist_data_cleaned WHERE customer_id = ?', (customer_id,))
    conn.commit()
    conn.close()
    return redirect('/dashboard')

if __name__ == '__main__':
    init_user_db()
    app.run(debug=True)
