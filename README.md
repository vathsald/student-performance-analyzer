
# Student Performance Analyzer

A GUI-based Student Performance Analyzer developed using Python. The application helps manage student records, analyze academic performance, and visualize marks and attendance through graphical representations.

## 🚀 Features

### Student Management
- Add new student records.
- View all student details in a table.
- Search students using registration number.
- Update student information.
- Delete student records.

### Performance Analysis
- Calculate average marks.
- Find the highest and lowest marks.
- Identify students scoring below 40.
- Calculate average attendance.
- Find the highest and lowest attendance.
- Identify students with attendance below 75%.

### Data Visualization
- Generate bar graphs for student marks.
- Generate bar graphs for student attendance.

## 🛠️ Technologies Used

- Python
- Tkinter – Graphical User Interface
- SQLite3 – Database management
- Pandas – Data handling and analysis
- Matplotlib – Data visualization

## 🗄️ Database Structure

The application uses an SQLite database named `students.db`.

The `students` table contains:

| Column | Data Type | Description |
|---|---|---|
| name | TEXT | Student name |
| age | INTEGER | Student age |
| regno | TEXT | Registration number |
| contact | TEXT | Contact number |
| marks | REAL | Student marks |
| attendance | REAL | Attendance percentage |
| blood_group | TEXT | Blood group |

## 📋 Requirements

- Python 3.x
- Pandas
- Matplotlib
- Tkinter (usually included with Python)

Install the required libraries:

```bash
pip install pandas matplotlib
```

## ▶️ How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/vathsald/student-performance-analyzer.git
   ```

2. Open the project folder:

   ```bash
   cd student-performance-analyzer
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## 📁 Project Structure

```text
student-performance-analyzer/
│
├── main.py
├── student.py
├── management.py
├── database.py
├── analysis.py
├── graphs.py
├── students.db
└── .gitignore
```

## 📚 Learning Outcomes

- Building desktop applications using Tkinter.
- Connecting Python applications with SQLite.
- Performing CRUD operations.
- Working with Pandas for data analysis.
- Creating graphs using Matplotlib.
- Organizing Python applications into multiple modules.

## 👨‍💻 Author

**Vathsal**

- GitHub: https://github.com/vathsald
- LinkedIn: https://www.linkedin.com/in/vathsald
