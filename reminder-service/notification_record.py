from datetime import datetime


class NotificationRecord:
    def __init__(self, student_assignment):
        self.student_assignment = student_assignment
        self.status = None
        self.timestamp = None
        self.message = None

    def recordSent(self):
        self.status = "Sent"
        self.timestamp = datetime.now()
        self.message = "Warning notification sent successfully."

    def recordFailure(self):
        self.status = "Failed"
        self.timestamp = datetime.now()
        self.message = "Warning notification could not be delivered."

    def recordSkipped(self):
        self.status = "Skipped"
        self.timestamp = datetime.now()
        self.message = "No warning sent because the assignment is completed."