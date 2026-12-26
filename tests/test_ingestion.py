from app.whatsapp.ingestion import build_message


def test_build_message() -> None:
    message = build_message(
        message_id="message-1",
        chat_id="chat-1",
        sender_id="sender-1",
        text="Hello",
    )

    assert message.id == "message-1"
    assert message.chat_id == "chat-1"
    assert message.text == "Hello"
