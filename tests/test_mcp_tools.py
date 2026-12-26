import pytest

from app.intelligence.summarizer import summarize


@pytest.mark.asyncio
async def test_summarize_empty_messages() -> None:
    assert await summarize([]) == "No messages to summarize."


@pytest.mark.asyncio
async def test_summarize_messages() -> None:
    result = await summarize(["One", "Two"])
    assert "2 messages" in result
