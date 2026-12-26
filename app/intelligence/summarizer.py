from collections.abc import Iterable


async def summarize(messages: Iterable[str]) -> str:
    items = [item.strip() for item in messages if item.strip()]
    if not items:
        return "No messages to summarize."
    return f"{len(items)} messages: " + " ".join(items[-5:])
