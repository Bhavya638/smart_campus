from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "campus123"

# DATABASE

def init_db():

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            password TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# HOME

@app.route('/')
def home():
    return render_template('index.html')

# REGISTER

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO students(name,email,password) VALUES(?,?,?)",
            (name, email, password)
        )

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('register.html')

# LOGIN

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM students WHERE email=? AND password=?",
            (email, password)
        )

        user = cur.fetchone()

        conn.close()

        if user:
            session['student'] = user[1]
            return redirect('/dashboard')

        else:
            return "Invalid Login"

    return render_template('login.html')

# DASHBOARD

@app.route('/dashboard')
def dashboard():

    if 'student' not in session:
        return redirect('/login')

    return render_template(
        'dashboard.html',
        student=session['student']
    )

# ATTENDANCE

@app.route('/attendance')
def attendance():

    attendance_data = {
        "Python": "90%",
        "Java": "85%",
        "Database": "92%"
    }

    return render_template(
        'attendance.html',
        data=attendance_data
    )

# NOTICES

@app.route('/notices')
def notices():

    notice_list = [
        "Internal Exams start from Monday",
        "Project Submission on Friday",
        "Campus Interview next week"
    ]

    return render_template(
        'notices.html',
        notices=notice_list
    )

# LOGOUT

@app.route('/logout')
def logout():

    session.pop('student', None)

    return redirect('/')

# RUN

if __name__ == '__main__':
    app.run(debug=True)