#mcp_client.py
import asyncio
from typing import Optional, Any
from fastmcp import Client
from safe_print import safePrint

sp = safePrint()

class MCPClient:
    def __init__(self, path : str = "mcp_server.py"):
        self.client: Optional[Client] = None
        self.client = Client(path)
        sp.log("===== MCPClient Initialisiert =====")

    async def __aenter__(self):
        if not self.client:
            sp.log("MCP-Client: Client not initialized")
            raise RuntimeError("Client not initialized")
        sp.log("===== MCPClient entering MCP context =====")

        await self.client.__aenter__()   # forward to FastMCP
        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self.client:
            sp.log("===== MCP-Client: exiting context =====")
            await self.client.__aexit__(exc_type, exc, tb)
