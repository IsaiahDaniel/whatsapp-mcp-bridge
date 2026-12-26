from mcp.server.fastmcp import FastMCP


def register_prompts(mcp: FastMCP) -> None:
    @mcp.prompt()
    async def summarize_chat(chat_name: str) -> str:
        """Create a prompt for summarizing a WhatsApp chat."""
        return f"Summarize the WhatsApp chat '{chat_name}' and highlight action items."
