import pytest
from notifications import EmailNotifier, SmsNotifier, NotificationService

# The seam: every channel, whoever wrote it, must pass this same contract test.
@pytest.mark.parametrize("channel", [EmailNotifier, SmsNotifier])
def test_channel_meets_contract(channel):
    assert channel().send("alice", "Your password was reset") is True

def test_service_sends_to_every_channel():
    email, sms = EmailNotifier(), SmsNotifier()
    assert NotificationService([email, sms]).notify("alice", "hi")
    assert email.outbox and sms.sent
