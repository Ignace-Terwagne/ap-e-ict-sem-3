import sqlite3

con = sqlite3.connect('sqlite_experiment.db')
cur = con.cursor()

cur.execute('''CREATE TABLE IF NOT EXISTS Students
                ( id INTEGER PRIMARY KEY,
                  FirstName TEXT NOT NULL,
                  LastName TEXT NOT NULL);
            ''')

def add_student(first_name, last_name):
    cur.execute("INSERT INTO Students (FirstName, LastName) VALUES (?, ?)", (first_name, last_name))
    con.commit()

add_student("John", "Doe")
add_student("Jane", "Smith")
add_student("Alice", "Johnson")
