from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# MySQL Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="employee_mgt"
)

cursor = conn.cursor()

# Home Page - Read Data
@app.route('/')
def index():
    cursor.execute("SELECT * FROM employees")
    data = cursor.fetchall()
    return render_template('index.html', employees=data)

# Add Employee
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        department = request.form['department']
        salary = request.form['salary']

        sql = """
        INSERT INTO employees
        (name,email,department,salary)
        VALUES(%s,%s,%s,%s)
        """

        values = (name,email,department,salary)

        cursor.execute(sql, values)
        conn.commit()

        return redirect('/')

    return render_template('add.html')

# Edit Employee
@app.route('/edit/<int:id>', methods=['GET','POST'])
def edit(id):

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        department = request.form['department']
        salary = request.form['salary']

        sql = """
        UPDATE employees
        SET name=%s,email=%s,
        department=%s,salary=%s
        WHERE id=%s
        """

        values = (name,email,department,salary,id)

        cursor.execute(sql, values)
        conn.commit()

        return redirect('/')

    cursor.execute("SELECT * FROM employees WHERE id=%s",(id,))
    employee = cursor.fetchone()

    return render_template('edit.html', employee=employee)

# Delete Employee
@app.route('/delete/<int:id>')
def delete(id):

    cursor.execute(
        "DELETE FROM employees WHERE id=%s",
        (id,)
    )

    conn.commit()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
