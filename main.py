from fastapi import FastAPI

from app.api.routes import router
from app.database.connection import engine
from app.database.models import Base

app = FastAPI(title="WhatsApp MCP Bridge")
app.include_router(router, prefix="/api")


@app.on_event("startup")
async def create_tables() -> None:
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)


def main() -> None:
    import uvicorn

    from app.config import get_settings

    settings = get_settings()
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.environment == "development",
    )


if __name__ == "__main__":
    main()
