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


def update():
    reg_no = input(" Enter the regno of student to update:")

    choice = int(input("""What do you want to change?

    1. Name
    2. Age
    3. Contact
    4. Marks
    5. Attendance
    6. Blood Group
    
    """))

    if choice == 1:
        u_column = "name"
        updated_value = input("Enter the updated name: ")
    elif choice == 2:
        u_column = "age"
        updated_value = input("Enter the updated age: ")
    elif choice == 3:
        u_column = "contact"
        updated_value = int(input("Enter the updated contact: "))
    elif choice == 4:
        u_column = "marks"
        updated_value = int(input("Enter the updated marks: "))
    elif choice == 5:
        u_column = "attendance"
        updated_value = int(input("Enter the updated attendance: "))
    elif choice == 6:
        u_column = "blood_group"
        updated_value = input("Enter the updated blood type: ")

    query = f"""
    UPDATE students
    SET {u_column} = ?
    WHERE regno = ?
"""

    cursor.execute(query, (updated_value, reg_no))

    conn.commit()


def delete():
    reg_no = input(" Enter the regno of student to delete:")

    dele = """
    DELETE FROM students
    WHERE regno = ?
    """
    cursor.execute(dele, (reg_no,))
    conn.commit()


def search_student():
    reg_no = input(" Enter the regno of student to search:")
    ser = f"SELECT * FROM students WHERE regno = ?"
    cursor.execute(ser, (reg_no,))
    data = cursor.fetchone()
    print(data)


def view_students():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    print(student_data)
