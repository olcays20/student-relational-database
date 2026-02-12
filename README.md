# 🎓 Student Grade Management System

A simple, relational database management system built with **Python** and **SQLite**. This CLI (Command Line Interface) application allows users to manage student records, assign grades, and calculate averages efficiently.

## 🚀 Key Features

* **Student Registration:** Add new students with auto-incremented IDs.
* **Grade Assignment:** Assign grades to students using their unique ID (Foreign Key validation included).
* **Data Visualization:** View a comprehensive list of all students and their grades using SQL **LEFT JOIN** (shows students even without grades).
* **Performance Analysis:** Calculate and display the grade point average (GPA) for each student.

## 🛠️ Technologies Used

* **Python 3.x:** Core logic and interface.
* **SQLite3:** Relational database for persistent data storage.

## 💻 How to Run

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/olcays20/student-relational-database.git](https://github.com/olcays20/student-relational-database.git)
    ```

2.  **Navigate to the project directory:**
    ```bash
    cd student-relational-database
    ```

3.  **Run the application:**
    ```bash
    python app.py
    ```

## 📂 Database Structure

The project uses two main tables with a one-to-many relationship:
* **Students:** `id` (PK), `name`, `age`
* **Grades:** `id` (PK), `student_id` (FK), `course`, `grade`

---
*Developed by [Olcay](https://github.com/olcays20)*
