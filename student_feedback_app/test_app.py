import tempfile
import unittest
from pathlib import Path

import app as feedback_app


class FeedbackApiTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        feedback_app.DATABASE = Path(self.temporary_directory.name) / "test_feedback.db"
        feedback_app.initialize_database()
        self.client = feedback_app.app.test_client()

    def tearDown(self):
        self.temporary_directory.cleanup()

    def test_submit_and_retrieve_feedback(self):
        response = self.client.post(
            "/feedback",
            json={
                "student_name": "Asha Rao",
                "course_name": "Python Basics",
                "rating": 5,
                "comments": "Clear and useful lessons.",
            },
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            response.get_json()["message"], "Feedback submitted successfully."
        )

        records = self.client.get("/feedback").get_json()
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["Student_Name"], "Asha Rao")
        self.assertEqual(records[0]["Rating"], 5)

    def test_rejects_missing_required_fields(self):
        response = self.client.post(
            "/feedback",
            json={"student_name": "Asha Rao", "rating": 4},
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("required", response.get_json()["error"])

    def test_rejects_ratings_outside_range_or_not_whole_numbers(self):
        valid_fields = {
            "student_name": "Asha Rao",
            "course_name": "Python Basics",
            "comments": "Good course.",
        }
        for rating in (0, 6, "five", 2.5, True):
            with self.subTest(rating=rating):
                response = self.client.post(
                    "/feedback",
                    json=dict(valid_fields, rating=rating),
                )
                self.assertEqual(response.status_code, 400)

    def test_rejects_blank_required_fields(self):
        response = self.client.post(
            "/feedback",
            json={
                "student_name": "  ",
                "course_name": "Python Basics",
                "rating": 3,
                "comments": "Okay.",
            },
        )
        self.assertEqual(response.status_code, 400)

    def test_rejects_non_json_request_body(self):
        response = self.client.post("/feedback", data="not json")
        self.assertEqual(response.status_code, 400)

    def test_feedback_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'fetch("/feedback")', response.data)


if __name__ == "__main__":
    unittest.main()
