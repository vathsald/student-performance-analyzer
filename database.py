import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
    name TEXT,
    age INTEGER,
    regno TEXT,
    contact TEXT,
    marks REAL,
    attendance REAL,
    blood_group TEXT)""")
conn.commit()
