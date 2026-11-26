import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

from flask import Flask, jsonify, render_template, request


app = Flask(__name__)
DATABASE = Path(__file__).with_name("clinic.db")
DOCTORS = [
    ("D101", "Dr. Ravi"),
    ("D102", "Dr. Meena"),
    ("D103", "Dr. John"),
]


def connect_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    with closing(connect_db()) as connection:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS Doctors (
                    Doctor_ID TEXT PRIMARY KEY,
                    Doctor_Name TEXT NOT NULL
                )
                """
            )
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS Appointments (
                    Appointment_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                    Patient_Name TEXT NOT NULL,
                    Doctor_ID TEXT NOT NULL,
                    Appointment_Date TEXT NOT NULL,
                    Appointment_Time TEXT NOT NULL,
                    FOREIGN KEY (Doctor_ID) REFERENCES Doctors (Doctor_ID),
                    UNIQUE (Doctor_ID, Appointment_Date, Appointment_Time)
                )
                """
            )
            connection.executemany(
                "INSERT OR IGNORE INTO Doctors (Doctor_ID, Doctor_Name) VALUES (?, ?)",
                DOCTORS,
            )


initialize_database()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/doctors")
def get_doctors():
    with closing(connect_db()) as connection:
        doctors = connection.execute(
            "SELECT Doctor_ID, Doctor_Name FROM Doctors ORDER BY Doctor_ID"
        ).fetchall()
    return jsonify([dict(doctor) for doctor in doctors])


@app.post("/appointment")
def create_appointment():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Request body must be a JSON object."), 400

    patient_name = data.get("patient_name")
    doctor_id = data.get("doctor_id")
    appointment_date = data.get("date")
    appointment_time = data.get("time")

    if not all(
        isinstance(value, str) and value.strip()
        for value in (patient_name, doctor_id, appointment_date, appointment_time)
    ):
        return jsonify(error="Patient name, doctor, date, and time are required."), 400

    patient_name = patient_name.strip()
    doctor_id = doctor_id.strip()
    appointment_date = appointment_date.strip()
    appointment_time = appointment_time.strip()

    try:
        valid_date = datetime.strptime(appointment_date, "%Y-%m-%d")
        valid_time = datetime.strptime(appointment_time, "%H:%M")
    except ValueError:
        return jsonify(error="Date must be YYYY-MM-DD and time must be HH:MM."), 400

    if (
        valid_date.strftime("%Y-%m-%d") != appointment_date
        or valid_time.strftime("%H:%M") != appointment_time
    ):
        return jsonify(error="Date must be YYYY-MM-DD and time must be HH:MM."), 400

    try:
        with closing(connect_db()) as connection:
            with connection:
                doctor = connection.execute(
                    "SELECT 1 FROM Doctors WHERE Doctor_ID = ?", (doctor_id,)
                ).fetchone()
                if doctor is None:
                    return jsonify(error="Invalid doctor ID."), 400

                existing = connection.execute(
                    """
                    SELECT 1 FROM Appointments
                    WHERE Doctor_ID = ? AND Appointment_Date = ? AND Appointment_Time = ?
                    """,
                    (doctor_id, appointment_date, appointment_time),
                ).fetchone()
                if existing is not None:
                    return jsonify(error="That doctor is already booked for this time."), 409

                cursor = connection.execute(
                    """
                    INSERT INTO Appointments
                        (Patient_Name, Doctor_ID, Appointment_Date, Appointment_Time)
                    VALUES (?, ?, ?, ?)
                    """,
                    (patient_name, doctor_id, appointment_date, appointment_time),
                )
                appointment_id = cursor.lastrowid
    except sqlite3.IntegrityError as error:
        if "UNIQUE constraint failed: Appointments.Doctor_ID" in str(error):
            return jsonify(error="That doctor is already booked for this time."), 409
        raise

    return jsonify(
        message="Appointment booked successfully.",
        appointment_id=appointment_id,
    ), 201


@app.get("/appointments")
def get_appointments():
    with closing(connect_db()) as connection:
        appointments = connection.execute(
            """
            SELECT
                Appointments.Appointment_ID,
                Appointments.Patient_Name,
                Appointments.Doctor_ID,
                Doctors.Doctor_Name,
                Appointments.Appointment_Date,
                Appointments.Appointment_Time
            FROM Appointments
            JOIN Doctors ON Doctors.Doctor_ID = Appointments.Doctor_ID
            ORDER BY Appointments.Appointment_Date, Appointments.Appointment_Time
            """
        ).fetchall()
    return jsonify([dict(appointment) for appointment in appointments])


if __name__ == "__main__":
    app.run(debug=True)
