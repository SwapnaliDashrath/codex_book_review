from typing import Protocol

class Notifier(Protocol):
    """The one interface every channel implements."""
    def send(self, user_id: str, message: str) -> bool: ...

class EmailNotifier:
    def __init__(self): self.outbox = []
    def send(self, user_id: str, message: str) -> bool:
        self.outbox.append((f"{user_id}@example.com", message))
        return True

class SmsNotifier:
    def __init__(self): self.sent = []
    def send(self, user_id: str, message: str) -> bool:
        self.sent.append((user_id, message[:160]))
        return True

class NotificationService:
    """Callers use this. They never call a channel directly."""
    def __init__(self, channels: list[Notifier]): self.channels = channels
    def notify(self, user_id: str, message: str) -> bool:
        return all(ch.send(user_id, message) for ch in self.channels)
