import sqlite3
from pathlib import Path

from flask import Flask, jsonify


app = Flask(__name__)
DATABASE = Path(__file__).with_name("students.db")


def initialize_database():
    with sqlite3.connect(DATABASE) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS Students (
                Student_ID INTEGER PRIMARY KEY,
                Name TEXT,
                Department TEXT
            )
            """
        )
        student_count = connection.execute(
            "SELECT COUNT(*) FROM Students"
        ).fetchone()[0]
        if student_count == 0:
            connection.executemany(
                "INSERT INTO Students (Student_ID, Name, Department) VALUES (?, ?, ?)",
                [
                    (1, "Aarav Sharma", "CSE"),
                    (2, "Maya Patel", "ECE"),
                    (3, "Rohan Kumar", "CSE"),
                ],
            )


@app.get("/students")
def get_students():
    with sqlite3.connect(DATABASE) as connection:
        connection.row_factory = sqlite3.Row
        students = connection.execute(
            "SELECT Student_ID, Name, Department FROM Students"
        ).fetchall()
    return jsonify([dict(student) for student in students])


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
