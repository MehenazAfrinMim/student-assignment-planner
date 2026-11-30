import sys
from pathlib import Path
from datetime import datetime, timedelta

# Locate the student-work-service component.
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root / "student-work-service"))

from student_assignment import StudentAssignment
from reminder import Reminder
from notification_record import NotificationRecord
from notification_service import NotificationService


def run_warning_workflow(notification_should_succeed=True, completed=False):
    student = "Mim"
    assignment = "Software Engineering Assignment 4"

    student_assignment = StudentAssignment(
        student,
        assignment,
        is_completed=completed
    )

    reminder = Reminder(student_assignment)

    # Set the warning time to now.
    warning_time = datetime.now() - timedelta(seconds=1)
    reminder.setWarningTime(warning_time)

    notification_record = NotificationRecord(student_assignment)
    notification_service = NotificationService(notification_should_succeed)

    print("\n--- Incomplete Assignment Warning ---")

    try:
        if datetime.now() < reminder.warning_time:
            print("The warning time has not arrived yet.")
            return

        if not reminder.trigger():
            notification_record.recordSkipped()
            print(notification_record.message)
            return

        notification_service.deliverWarning(student, assignment)
        notification_record.recordSent()
        print(notification_record.message)

    except ConnectionError as error:
        notification_record.recordFailure()
        print(f"Notification error: {error}")
        print(notification_record.message)

    print(f"Notification status: {notification_record.status}")


if __name__ == "__main__":
    run_warning_workflow()