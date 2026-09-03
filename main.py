import tkinter as tk
from tkinter import messagebox, ttk
from student import Student
from management import add_students, update, delete, view_students, search_student
from analysis import (
    average_marks,
    highest_marks,
    lowest_marks,
    low_marks,
    average_attendance,
    highest_attendance,
    low_attendance,
    lowest_attendance,
)
from graphs import marks_graph, attendance_graph

columns = (
    "Name",
    "Age",
    "Reg No",
    "Contact",
    "Marks",
    "Attendance",
    "Blood Group",
)


def create_field(parent, text):
    label = tk.Label(parent, text=text)
    label.pack()
    entry = tk.Entry(parent)
    entry.pack()

    return entry


def add_student_window():
    add_window = tk.Toplevel(window)
    add_window.title("Add Students")
    label = tk.Label(add_window, text="Add New Student")
    label.pack()
    name_entry = create_field(add_window, "Name:")
    age_entry = create_field(add_window, "Age:")
    regno_entry = create_field(add_window, "Register Number:")
    contact_entry = create_field(add_window, "Contact Number:")
    marks_entry = create_field(add_window, "Marks:")
    attendance_entry = create_field(add_window, "Attendance:")
    bloodgrp_entry = create_field(add_window, "Blood Type:")

    def save_student():
        name = name_entry.get()
        age = age_entry.get()
        regno = regno_entry.get()
        contact = contact_entry.get()
        marks = marks_entry.get()
        attendance = attendance_entry.get()
        blood_group = bloodgrp_entry.get()

        print(name, age, regno, contact, marks, attendance, blood_group)
        student = Student(name, age, regno, contact, marks, attendance, blood_group)
        add_students(student)
        messagebox.showinfo("Success", "Student added successfully!")
        name_entry.delete(0, tk.END)
        age_entry.delete(0, tk.END)
        regno_entry.delete(0, tk.END)
        contact_entry.delete(0, tk.END)
        marks_entry.delete(0, tk.END)
        attendance_entry.delete(0, tk.END)
        bloodgrp_entry.delete(0, tk.END)

    save_button = tk.Button(add_window, text="Save Student", command=save_student)
    save_button.pack()


def view_students_window():
    view_window = tk.Toplevel(window)
    view_window.title("View Students")
    view_window.geometry("900x400")

    label = tk.Label(view_window, text="View Students")
    label.pack()

    table = ttk.Treeview(
        view_window,
        columns=columns,
        show="headings",
    )

    def create_headings(table, columns):
        for column in columns:
            table.column(column, width=120)
        for column in columns:
            table.heading(column, text=column)

    create_headings(table, columns)
    student_data = view_students()
    for index, row in student_data.iterrows():
        table.insert("", "end", values=tuple(row))
    table.pack(fill="both", expand=True)


def search_student_window():
    search_window = tk.Toplevel(window)
    search_window.title("Search Student")
    label = tk.Label(search_window, text="Search Student")
    label.pack()
    reg_entry = create_field(search_window, "Registor Number")

    def display_student_details(result):
        text = ""
        for i in range(len(columns)):
            text += f"{columns[i]}: {result[i]}\n"
        result_label.configure(text=text)

    def search():
        regno = reg_entry.get()
        result = search_student(regno)
        if result:
            display_student_details(result)
        else:
            result_label.configure(text=f"Student with {regno} not found")

    result_label = tk.Label(search_window, text="")
    result_label.pack()
    search_button = tk.Button(search_window, text="Search", command=search)
    search_button.pack()


def update_student_window():

    update_window = tk.Toplevel(window)
    update_window.title("Update Student")
    label = tk.Label(update_window, text="Update Student")
    label.pack()
    reg_entry = create_field(update_window, "Register Number")
    update_field = ttk.Combobox(
        update_window,
        values=("Name", "Age", "Contact", "Marks", "Attendance", "Blood_Group"),
    )
    update_field.pack()

    def update_student():
        reg_no = reg_entry.get()
        updated_value = new_value_entry.get()
        choice = update_field.get().lower()
        update(choice, updated_value, reg_no)
        messagebox.showinfo("Success", "Student updated successfully!")
        reg_entry.delete(0, tk.END)
        new_value_entry.delete(0, tk.END)

    def display_student_details(result):
        text = ""
        for i in range(len(columns)):
            text += f"{columns[i]}: {result[i]}\n"
        result_label.configure(text=text)

    def find_student():
        reg_no = reg_entry.get()
        result = search_student(reg_no)
        if result:
            display_student_details(result)
        else:
            result_label.configure(text="Student not Found")

    new_value_entry = create_field(update_window, "New Value")

    result_label = tk.Label(update_window, text="")
    result_label.pack()
    enter_button = tk.Button(update_window, text="Enter", command=find_student)
    enter_button.pack()
    update_button = tk.Button(update_window, text="Update", command=update_student)
    update_button.pack()


def delete_student_window():
    delete_window = tk.Toplevel(window)
    delete_window.title("Delete Student")
    label = tk.Label(delete_window, text="Delete Student")
    label.pack()
    reg_entry = create_field(delete_window, text="Register Number")

    def delete_student():
        reg_no = reg_entry.get()
        delete(reg_no)
        messagebox.showinfo("Success", " Student deleted successful!")

    def find_student():
        reg_no = reg_entry.get()
        result = search_student(reg_no)
        if result:
            return_label.configure(text=f"{result}")
        else:
            return_label.configure(text="Student not Found")

    return_label = tk.Label(delete_window, text="")
    return_label.pack()
    enter_button = tk.Button(delete_window, text="Enter", command=find_student)
    enter_button.pack()
    delete_button = tk.Button(delete_window, text="Delete", command=delete_student)
    delete_button.pack()

    graph_window = tk.Toplevel(window)
    graph_window.title("Student Graphs")


def analysis_window():
    analysis_win = tk.Toplevel(window)
    analysis_win.title("Student Analysis")

    result_label = tk.Label(analysis_win, text="")
    result_label.pack()

    def show_average_marks():
        result = average_marks()
        result_label.config(text=f"Average Marks: {result}")

    def show_highest_marks():
        result = highest_marks()
        result_label.config(text=f"Highest Marks: {result}")

    def show_lowest_marks():
        result = lowest_marks()
        result_label.config(text=f"Lowest Marks: {result}")

    def show_low_marks():
        result = low_marks()
        result_label.config(text=f"Students with Low Marks:\n{result}")

    def show_average_attendance():
        result = average_attendance()
        result_label.config(text=f"Average Attendance: {result}")

    def show_highest_attendance():
        result = highest_attendance()
        result_label.config(text=f"Highest Attendance: {result}")

    def show_lowest_attendance():
        result = lowest_attendance()
        result_label.config(text=f"Lowest Attendance: {result}")

    def show_low_attendance():
        result = low_attendance()
        result_label.config(text=f"Students with Low Attendance:\n{result}")

    tk.Button(analysis_win, text="Average Marks", command=show_average_marks).pack()

    tk.Button(analysis_win, text="Highest Marks", command=show_highest_marks).pack()

    tk.Button(analysis_win, text="Lowest Marks", command=show_lowest_marks).pack()

    tk.Button(analysis_win, text="Low Marks Students", command=show_low_marks).pack()

    tk.Button(
        analysis_win, text="Average Attendance", command=show_average_attendance
    ).pack()

    tk.Button(
        analysis_win, text="Highest Attendance", command=show_highest_attendance
    ).pack()

    tk.Button(
        analysis_win, text="Lowest Attendance", command=show_lowest_attendance
    ).pack()

    tk.Button(
        analysis_win, text="Low Attendance Students", command=show_low_attendance
    ).pack()


def graph_window():
    graph_win = tk.Toplevel(window)
    graph_win.title("Student Graphs")

    tk.Button(graph_win, text="Marks Graph", command=marks_graph).pack()

    tk.Button(graph_win, text="Attendance Graph", command=attendance_graph).pack()


window = tk.Tk()
window.title("Student Performance Analyzer")
heading = tk.Label(window, text="Student Performance Analyzer")
heading.pack()
add_button = tk.Button(window, text="Add Student", command=add_student_window)
view_button = tk.Button(window, text="View Students", command=view_students_window)
search_button = tk.Button(window, text="Search Student", command=search_student_window)
update_button = tk.Button(window, text="Update Student", command=update_student_window)
delete_button = tk.Button(window, text="Delete Student", command=delete_student_window)
analysis_button = tk.Button(window, text="Student Analysis", command=analysis_window)

graph_button = tk.Button(window, text="Graphs", command=graph_window)

add_button.pack()
view_button.pack()
search_button.pack()
update_button.pack()
delete_button.pack()
analysis_button.pack()
graph_button.pack()


window.mainloop()
