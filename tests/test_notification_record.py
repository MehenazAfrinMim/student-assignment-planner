import sys
from pathlib import Path
import unittest

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root / "student-work-service"))
sys.path.insert(0, str(project_root / "reminder-service"))

from student_assignment import StudentAssignment
from notification_record import NotificationRecord


class TestNotificationRecord(unittest.TestCase):

    def setUp(self):
        assignment = StudentAssignment(
            "Student",
            "Software Engineering Assignment 4"
        )
        self.record = NotificationRecord(assignment)

    def test_record_sent(self):
        self.record.recordSent()
        self.assertEqual(self.record.status, "Sent")
        self.assertIsNotNone(self.record.timestamp)

    def test_record_failure(self):
        self.record.recordFailure()
        self.assertEqual(self.record.status, "Failed")
        self.assertIsNotNone(self.record.timestamp)

    def test_record_skipped(self):
        self.record.recordSkipped()
        self.assertEqual(self.record.status, "Skipped")
        self.assertIsNotNone(self.record.timestamp)


if __name__ == "__main__":
    unittest.main()