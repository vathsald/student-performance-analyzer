import pandas as pd
from database import conn


def average_marks():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    average = student_data["marks"].mean()
    return average


def highest_marks():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    highest = student_data["marks"].max()
    highest_index = student_data["marks"].idxmax()
    student_name = student_data.loc[highest_index, "name"]

    return student_name, highest


def lowest_marks():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    lowest = student_data["marks"].min()
    lowest_index = student_data["marks"].idxmin()
    student_name = student_data.loc[lowest_index, "name"]

    return student_name, lowest


def low_marks():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    low_students = student_data[student_data["marks"] < 40][["name", "marks"]]

    return low_students


def average_attendance():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    average = student_data["attendance"].mean()

    return average


def highest_attendance():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    highest = student_data["attendance"].max()
    highest_index = student_data["attendance"].idxmax()
    student_name = student_data.loc[highest_index, "name"]

    return student_name, highest


def lowest_attendance():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    lowest = student_data["attendance"].min()
    lowest_index = student_data["attendance"].idxmin()
    student_name = student_data.loc[lowest_index, "name"]

    return student_name, lowest


def low_attendance():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)

    low_students = student_data[student_data["attendance"] < 75][["name", "attendance"]]

    return low_students
