from mcp.server.fastmcp import FastMCP


def register_resources(mcp: FastMCP) -> None:
    @mcp.resource("whatsapp://status")
    async def status() -> str:
        return "WhatsApp MCP bridge is initialized."
