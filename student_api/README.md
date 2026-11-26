# College Student API

A beginner-friendly Flask REST API backed by SQLite.

## Setup

1. Open a terminal in the `student_api` folder.
2. (Optional) Create and activate a virtual environment.
3. Install Flask:

   ```bash
   python -m pip install Flask
   ```

4. Start the API:

   ```bash
   python app.py
   ```

On the first run, `students.db` and its `Students` table are created with three sample students. The database is kept in this folder.

## Endpoint

With the server running, open `http://127.0.0.1:5000/students` to get all students as JSON:

```json
[
  {
    "Department": "CSE",
    "Name": "Aarav Sharma",
    "Student_ID": 1
  },
  {
    "Department": "ECE",
    "Name": "Maya Patel",
    "Student_ID": 2
  },
  {
    "Department": "CSE",
    "Name": "Rohan Kumar",
    "Student_ID": 3
  }
]
```

## SQL example: CSE students

Run this query against `students.db` to display only CSE students:

```sql
SELECT Student_ID, Name, Department
FROM Students
WHERE Department = 'CSE';
```

Output:

```text
Student_ID | Name         | Department
1          | Aarav Sharma | CSE
3          | Rohan Kumar  | CSE
```
