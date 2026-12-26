from mcp.server.fastmcp import FastMCP

from app.mcp.prompts import register_prompts
from app.mcp.resources import register_resources
from app.mcp.tools import register_tools

mcp = FastMCP("whatsapp-mcp-bridge")
register_tools(mcp)
register_resources(mcp)
register_prompts(mcp)
