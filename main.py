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

    columns=(
                "Name",
                "Age",
                "Reg No",
                "Contact",
                "Marks",
                "Attendance",
                "Blood Group",
            ),

    table = ttk.Treeview(
        view_window,
        columns=columns,
        show="headings",
    )
    
    
    def create_headings(table, columns):
        for column in columns:
            table.heading(column, text=column)
    create_headings(table, columns)

    table.pack(fill="both", expand=True)
        

window = tk.Tk()
window.title("Student Performance Analyzer")
heading = tk.Label(window, text="Student Performance Analyzer")
heading.pack()
add_button = tk.Button(window, text="Add Student", command=add_student_window)
view_button = tk.Button(window, text="View Students", command=view_students_window)
add_button.pack()
view_button.pack()


window.mainloop()
