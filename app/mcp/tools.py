from mcp.server.fastmcp import FastMCP

from app.intelligence.summarizer import summarize


def register_tools(mcp: FastMCP) -> None:
    @mcp.tool()
    async def summarize_messages(messages: list[str]) -> str:
        """Summarize a list of WhatsApp messages."""
        return await summarize(messages)
