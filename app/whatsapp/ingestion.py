from datetime import datetime

from app.database.models import Message


def build_message(
    message_id: str,
    chat_id: str,
    sender_id: str,
    text: str,
    timestamp: datetime | None = None,
) -> Message:
    return Message(
        id=message_id,
        chat_id=chat_id,
        sender_id=sender_id,
        text=text,
        timestamp=timestamp or datetime.now(),
    )
