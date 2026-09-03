import pandas as pd

from database import conn, cursor


def add_students(student):

    cursor.execute(
        """
        INSERT INTO students (
            name, age, regno, contact,
            marks, attendance, blood_group
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            student.name,
            student.age,
            student.regno,
            student.contact,
            student.marks,
            student.attendance,
            student.blood_type,
        ),
    )
    conn.commit()


def update(choice, updated_value, reg_no):

    query = f"""
    UPDATE students
    SET {choice} = ?
    WHERE regno = ?
"""

    cursor.execute(query, (updated_value, reg_no))

    conn.commit()


def delete(reg_no):
    

    dele = """
    DELETE FROM students
    WHERE regno = ?
    """
    cursor.execute(dele, (reg_no,))
    conn.commit()


def search_student(reg_no):

    ser = f"SELECT * FROM students WHERE regno = ?"
    cursor.execute(ser, (reg_no,))
    data = cursor.fetchone()
    return data


def view_students():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    return student_data
