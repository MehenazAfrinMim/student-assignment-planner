class NotificationService:
    def __init__(self, should_succeed=True):
        self.should_succeed = should_succeed

    def deliverWarning(self, student, assignment):
        if not self.should_succeed:
            raise ConnectionError("Notification service is unavailable.")

        print(
            f"WARNING sent to {student}: "
            f"Your assignment '{assignment}' is still incomplete."
        )

        return True