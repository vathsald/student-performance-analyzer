import pandas as pd
from database import conn


def average_marks():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    average_marks = student_data["marks"].mean()
    print(average_marks)


def highest_marks():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)
    highest_marks = student_data["marks"].max()
    highest_index = student_data["marks"].idxmax()
    student_name = student_data.loc[highest_index, "name"]
    print(student_name, highest_marks)


def lowest_marks():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)
    lowest_marks = student_data["marks"].min()
    lowest_index = student_data["marks"].idxmin()
    student_name = student_data.loc[lowest_index, "name"]
    print(student_name, lowest_marks)


def low_marks():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)
    low_marks = student_data[student_data["marks"] < 40][["name", "marks"]]
    print(low_marks)


def average_attendance():
    student_data = pd.read_sql_query("SELECT *FROM students", conn)
    average_attendance = student_data["attendance"].mean()
    print("Average Attendance :", average_attendance)


def highest_attendance():
    student_data = pd.read_sql_query("SELECT *FROM students", conn)
    highest_attendance = student_data["attendance"].max()
    highest_index = student_data["attendance"].idxmax()
    student_name = student_data.loc[highest_index, "name"]
    print(student_name, highest_attendance)


def lowest_attendance():
    student_data = pd.read_sql_query("SELECT *FROM students", conn)
    lowest_attendance = student_data["attendance"].min()
    lowest_index = student_data["attendance"].idxmin()
    student_name = student_data.loc[lowest_index, "name"]
    print(student_name, lowest_attendance)


def low_attendance():
    student_data = pd.read_sql_query("SELECT *FROM students", conn)
    low_students = student_data[student_data["attendance"] < 75][["name", "attendance"]]
    print(low_students)
