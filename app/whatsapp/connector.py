class WhatsAppConnector:
    """Placeholder connector for the WhatsApp transport implementation."""

    async def connect(self) -> None:
        raise NotImplementedError("Configure a WhatsApp transport connector")

    async def disconnect(self) -> None:
        return None
