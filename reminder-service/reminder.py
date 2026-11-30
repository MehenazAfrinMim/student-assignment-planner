from datetime import datetime


class Reminder:
    def __init__(self, student_assignment):
        self.student_assignment = student_assignment
        self.warning_time = None

    def setWarningTime(self, warning_time):
        if not isinstance(warning_time, datetime):
            raise ValueError("Warning time must be a valid date and time.")

        self.warning_time = warning_time

    def trigger(self):
        if self.warning_time is None:
            raise ValueError("Warning time has not been set.")

        return self.checkAssignmentStatus()

    def checkAssignmentStatus(self):
        return not self.student_assignment.isCompleted()