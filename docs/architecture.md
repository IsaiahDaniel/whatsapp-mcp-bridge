# Architecture

The application is organized around independently replaceable modules:

- `app/whatsapp`: connector, ingestion, group discovery, and sending
- `app/mcp`: MCP server, tools, resources, and prompts
- `app/intelligence`: summarization, search, and response generation
- `app/database`: SQLAlchemy models, connection management, and repositories
- `app/security`: chat permissions and outbound-action approvals
- `app/api`: HTTP API routes

`main.py` creates the FastAPI application and initializes database tables at startup.
