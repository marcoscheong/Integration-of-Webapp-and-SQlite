import os
import sqlite3
from flask import Flask, render_template, request, redirect, session, url_for
from dotenv import load_dotenv
import database_utils as db

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
app.config['TEMPLATES_AUTO_RELOAD'] = True #auto reloads HTML file

## ========= Admin Authentication Routes ===========
## DO NOT MODIFY THIS SECTION
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if db.authenticate(username, password):
            session['user'] = username
            return redirect(url_for('admin'))

        return render_template('login.html', msg=['Login failed! Invalid credentials!', 'red'])
    
    # Check for a logout message in URL
    message_text = request.args.get('msg')
    if message_text:
        return render_template('login.html', msg=[message_text, 'blue'])

    # Pass empty list if no message
    return render_template('login.html', msg=['', ''])

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login', msg='You were successfully logged out!'))
    
## ========= Student Mgt Routes ===========
## Implement the tasks as required below
@app.route('/admin')
def admin():
    if not db.is_logged_in():
        return redirect(url_for('login'))
    
    return render_template('admin.html', username=session['user'])


@app.route('/add_record', methods=['GET', 'POST'])
def add_record():
    if not db.is_logged_in():
        return redirect(url_for('login'))

    if request.method == 'POST':
        # TASK 2: Add a new Student Record to the database
        # Uncomment and complete the code below
        student_id = request.form['student_id']
        student_name = request.form['student_name']
        tshirt_size = request.form['tshirt_size']
        class_id = request.form['class_id']
        year_enrolled = request.form['year_enrolled']
        cca = request.form['cca']
        graduated = request.form['graduated']

        sql_query = """ INSERT INTO "student"
                        VALUES (?, ?, ?, ?, ?, ?, ?)

        """
        params = (student_id, student_name, tshirt_size, class_id, year_enrolled, cca, graduated         
        )
        rows_affected = db.db_execute(sql_query, params)
        
        if rows_affected == 1:
            msg = ['Record successfully inserted.', 'blue']
        else:
            msg = ['An error occurred during insertion.', 'red']
            
        return render_template('add_record.html', msg=msg)

    return render_template('add_record.html', msg=['', ''])


@app.route('/del_record', methods=['GET', 'POST'])
def del_record():
    if not db.is_logged_in():
        return redirect(url_for('login'))

    if request.method == 'POST':
        # TASK 3: Delete a Student Record from the database
        # Write your code below
        student_id = request.form['student_id']

        sql_query = """ DELETE FROM "student"
                        WHERE "student_id" = ? """

        params = (student_id,)
        rows_affected = db.db_execute(sql_query, params)

        if rows_affected == 1:
            msg = ['Record sucessfully deleted', 'blue']
         
        else:
            msg = ['Record does not exist', 'red']

        return render_template('del_record.html', msg=msg)
        
    return render_template('del_record.html', msg=['', ''])


@app.route('/upd_record', methods=['GET', 'POST'])
def upd_record():
    
    if not db.is_logged_in():
        return redirect(url_for('login'))

    if request.method == 'POST':
        # TASK 4: Update a Student Record in the database
        # Uncomment and complete the code below
       student_id = request.form.get('student_id')
       field_name = request.form.get('field_name')
       new_value = request.form.get('new_value')

       # List of allowed fields to prevent SQL injection via field_name
       allowed_fields = [
           'student_name', 'tshirt_size', 'class_id', 
           'year_enrolled', 'cca', 'graduated'
       ]

       if field_name not in allowed_fields:
           return render_template('upd_record.html', msg=['Invalid field selected!', 'red'])

       sql_query = f"""
           UPDATE "student" 
           SET {field_name} = ?
           WHERE "student_id" = ?;
       """
       params = new_value, student_id
       rows_affected = db.db_execute(sql_query, params)
       
       if rows_affected == 1:
           msg = ['Record successfully updated.', 'blue']
       elif rows_affected == 0:
           msg = ['Update failed: Student ID not found.', 'red']
       else:
           msg = ['An error occurred during update.', 'red']
           
       return render_template('upd_record.html', msg=msg)
    
    return render_template('upd_record.html', msg=['', ''])

@app.route('/view_record', methods=['GET', 'POST'])
def view_record():
    if not db.is_logged_in():
        return redirect(url_for('login'))

    if request.method == 'POST':
        # TASK 5: View a Student Record from the database
        # Write your code below
        sql_query = """ SELECT * FROM "student" 
                        WHERE "student_id" = ?
                    """
        student_id = request.form.get('student_id')
        params = (student_id,)
        record = db.db_execute(sql_query, params)
        if len(record) >= 1:
            msg = ['RECORD RETRIEVAL SUCCESS', 'blue']
    
        elif len(record) == 0:
            msg = ["No student found", 'red']
        
        return render_template('view_record.html', msg = msg, record = record)

    return render_template('view_record.html', msg=['', ''])

@app.route('/view_all')
def view_all():
    if not db.is_logged_in():
        return redirect(url_for('login'))

    # TASK 6: Fetch and display all records from student table
    # Write your code below
    sql_query = """ SELECT * FROM "student" """
    records = db.db_execute(sql_query)

    if len(records) >= 1:
        msg = ['DISPLAYED ALL STUDENTS', 'blue']
    
    else:
        msg = ['No students found', 'red']
    

    return render_template('view_all.html', msg=msg, records = records )

## ======================================
    
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug = True)


