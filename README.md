# WhatsApp MCP Bridge

A Python project scaffold for a WhatsApp ingestion, MCP tooling, search, and response system.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Setup

```bash
cp .env.example .env
uv sync
```

## Run

Start the HTTP API:

```bash
uv run whatsapp-mcp-bridge
```

The health endpoint is available at `http://127.0.0.1:8000/api/health`.

## Test

```bash
uv run pytest
uv run ruff check .
```