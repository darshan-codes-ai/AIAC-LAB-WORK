# Clinic Appointment Booking

A small Flask and SQLite app for viewing doctors and booking appointments.

## Run

From this folder, install Flask and start the app:

```bash
python -m pip install Flask
python app.py
```

The app creates `clinic.db` and seeds doctors D101 (Dr. Ravi), D102 (Dr. Meena), and D103 (Dr. John) on startup. Open <http://127.0.0.1:5000/> to use the booking form.

## API

- `GET /doctors` — list doctors as JSON.
- `POST /appointment` — book an appointment. Send JSON with `patient_name`, `doctor_id`, `date` (`YYYY-MM-DD`), and `time` (`HH:MM`).
- `GET /appointments` — list bookings as JSON, including doctor names.

A doctor can only have one appointment at the same date and time. Invalid fields and doctor IDs are rejected; duplicate time-slot bookings return HTTP 409. User-provided SQL values use parameterized queries.
