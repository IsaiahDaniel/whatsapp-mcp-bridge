from app.security.approval import requires_approval
from app.security.permissions import can_read_chat


def test_can_read_chat() -> None:
    assert can_read_chat("chat-1")
    assert not can_read_chat("")


def test_requires_approval() -> None:
    assert requires_approval("send_message")
    assert not requires_approval("search_messages")
