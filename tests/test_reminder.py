import sys
from pathlib import Path
import unittest

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root / "student-work-service"))
sys.path.insert(0, str(project_root / "reminder-service"))

from student_assignment import StudentAssignment
from reminder import Reminder


class TestReminder(unittest.TestCase):

    def setUp(self):
        self.student_assignment = StudentAssignment(
            "Student",
            "Software Engineering Assignment 4"
        )
        self.reminder = Reminder(self.student_assignment)

    def test_incomplete_assignment_triggers_warning(self):
        self.assertTrue(self.reminder.checkAssignmentStatus())

    def test_completed_assignment_skips_warning(self):
        self.student_assignment.markCompleted()
        self.assertFalse(self.reminder.checkAssignmentStatus())

    def test_warning_time_must_be_datetime(self):
        with self.assertRaises(ValueError):
            self.reminder.setWarningTime("tomorrow")

    def test_trigger_requires_warning_time(self):
        with self.assertRaises(ValueError):
            self.reminder.trigger()


if __name__ == "__main__":
    unittest.main()