from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'saad'

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",  # Change to your MySQL password
    database="finance_manager"
)
cursor = db.cursor()

# Routes

# Home Route - Dashboard (if logged in)
@app.route('/')
def home():
    if 'user_id' in session:
        return render_template('dashboard.html')  # We will create dashboard.html later
    return redirect(url_for('login'))

# Login Route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        cursor.execute("SELECT id, password_hash FROM users WHERE email=%s", (email,))
        user = cursor.fetchone()
        if user and check_password_hash(user[1], password):
            session['user_id'] = user[0]
            return redirect(url_for('home'))
        return "Invalid credentials"
    return render_template('login.html')

# Signup Route
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])
        cursor.execute("INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)",
                       (username, email, password))
        db.commit()
        return redirect(url_for('login'))
    return render_template('signup.html')

if __name__ == '__main__':
    app.run(debug=True)

@app.route('/add_expense', methods=['POST'])
def add_expense():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']
    category = request.form['category']
    amount = request.form['amount']
    description = request.form['description']

    cursor.execute("INSERT INTO categories (name) VALUES (%s)", (category,))
    db.commit()

    category_id = cursor.lastrowid
    cursor.execute("INSERT INTO expenses (user_id, category_id, amount, description) VALUES (%s, %s, %s, %s)",
                   (user_id, category_id, amount, description))
    db.commit()

    return redirect(url_for('home'))
