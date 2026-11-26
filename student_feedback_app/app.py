import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, jsonify, render_template, request


app = Flask(__name__)
DATABASE = Path(__file__).with_name("feedback.db")


def connect_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with closing(connect_db()) as connection:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS Feedback (
                    Feedback_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                    Student_Name TEXT NOT NULL,
                    Course_Name TEXT NOT NULL,
                    Rating INTEGER NOT NULL CHECK (Rating BETWEEN 1 AND 5),
                    Comments TEXT NOT NULL
                )
                """
            )


initialize_database()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/feedback")
def get_feedback():
    with closing(connect_db()) as connection:
        records = connection.execute(
            """
            SELECT Feedback_ID, Student_Name, Course_Name, Rating, Comments
            FROM Feedback
            ORDER BY Feedback_ID DESC
            """
        ).fetchall()
    return jsonify([dict(record) for record in records])


@app.post("/feedback")
def submit_feedback():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Request body must be a JSON object."), 400

    student_name = data.get("student_name")
    course_name = data.get("course_name")
    comments = data.get("comments")
    rating_value = data.get("rating")

    if not all(
        isinstance(value, str) and value.strip()
        for value in (student_name, course_name, comments)
    ):
        return jsonify(
            error="Student name, course name, and comments are required."
        ), 400

    if isinstance(rating_value, bool):
        return jsonify(error="Rating must be a whole number from 1 to 5."), 400

    if isinstance(rating_value, int):
        rating = rating_value
    elif isinstance(rating_value, str) and rating_value.strip().isdigit():
        rating = int(rating_value.strip())
    else:
        return jsonify(error="Rating must be a whole number from 1 to 5."), 400

    if not 1 <= rating <= 5:
        return jsonify(error="Rating must be from 1 to 5."), 400

    with closing(connect_db()) as connection:
        with connection:
            cursor = connection.execute(
                """
                INSERT INTO Feedback (Student_Name, Course_Name, Rating, Comments)
                VALUES (?, ?, ?, ?)
                """,
                (
                    student_name.strip(),
                    course_name.strip(),
                    rating,
                    comments.strip(),
                ),
            )
            feedback_id = cursor.lastrowid

    return jsonify(
        message="Feedback submitted successfully.",
        feedback_id=feedback_id,
    ), 201


if __name__ == "__main__":
    app.run(debug=True)
