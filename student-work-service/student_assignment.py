class StudentAssignment:
    def __init__(self, student, assignment, is_completed=False):
        self.student = student
        self.assignment = assignment
        self.completed = is_completed

    def isCompleted(self):
        return self.completed

    def markCompleted(self):
        self.completed = True

    def markIncomplete(self):
        self.completed = False