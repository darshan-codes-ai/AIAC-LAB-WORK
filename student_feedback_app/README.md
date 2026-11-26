# Student Course Feedback

A simple Flask, SQLite, HTML, CSS, and JavaScript feedback application.

## Setup and run

From a terminal, enter this folder, install Flask, and start the app:

```bash
python -m pip install Flask
python app.py
```

Open <http://127.0.0.1:5000/> in a browser. The app creates `feedback.db` and its `Feedback` table automatically. Ratings must be whole numbers from 1 through 5. Student name, course name, rating, and comments are required.

## API

### `POST /feedback`

Submits one feedback record as JSON:

```json
{
  "student_name": "Asha Rao",
  "course_name": "Python Basics",
  "rating": 5,
  "comments": "Clear and useful lessons."
}
```

Returns HTTP `201` with a confirmation message and the new `feedback_id`. Missing fields, non-JSON bodies, or ratings outside 1–5 return HTTP `400` with an `error` message.

### `GET /feedback`

Returns all feedback records as a JSON array, newest first. Each record contains `Feedback_ID`, `Student_Name`, `Course_Name`, `Rating`, and `Comments`.

## Tests

Run the API and validation tests from this folder:

```bash
python -m unittest -v
```
