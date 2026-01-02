from datetime import datetime, timedelta, time
from time import sleep


class Notification:
    def __init__(self, user_id: str, message: str, send_at: datetime, priority="normal"):
        self.user_id = user_id
        self.message = message
        self.send_at = send_at
        self.priority = priority

    def send(self):
        print(f"[{self.priority}] {message}")

    def __repr__(self):
        return f"Notification(to={self.user_id}, at={self.send_at}, msg={self.message})"


class Schedule:
    def __init__(self):
        self.notifications = []

    def schedule(self, notification: Notification):
        self.notifications.append(notification)

    def _send(self, notification: Notification):
        print(f"INFO: Sending notification to user_id='{notification.user_id}': '{notification.message}'")

    def run_pending(self):
        now = datetime.now()
        to_send = [n for n in self.notifications if n.send_at <= now]

        for notification in to_send:
            self._send(notification)
            self.notifications.remove(notification)


schedule = Schedule()

user_id = input("Enter your user ID: ")
message = input("Enter your message: ")

notification = Notification(
    user_id=user_id,
    message=message,
    send_at=datetime.now() + timedelta(seconds=5)
)

schedule.schedule(notification)
print("Notification scheduled. Waiting...")
while True:
    schedule.run_pending()
    sleep(1)
