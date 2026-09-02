import matplotlib.pyplot as plt
import pandas as pd
from database import conn

def marks_graph():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)
    plt.bar(student_data["name"], student_data["marks"])
    plt.show()


def attendance_graph():
    student_data = pd.read_sql_query("SELECT * FROM students", conn)
    plt.bar(student_data["name"], student_data["attendance"])

    plt.show()