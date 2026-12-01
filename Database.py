import sqlite3

connection = sqlite3.connect('company.db')

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
id INTEGER PRIMARY KEY,
name TEXT,
age INTEGER,
department_id INTEGER,
salary INTEGER
);
""")

cursor.execute('DELETE from employees')

cursor.execute("""
INSERT INTO employees VALUES
(1, 'Alice', 26, 1, 35000),
(2, 'Ram', 27, 1, 59000),
(3, 'Shyam', 23, 3, 55000),
(4, 'Gaurav', 25, 2, 70000),
(5, 'Yatendra', 21, 3, 50000),
(6, 'Jack', 29, 2, 40000),
(7, 'Sonu', 34, 3, 30000),
(8, 'Varun', 32, 2, 32000);
""")

connection.commit()
connection.close()

print('DATABASE CREATED')