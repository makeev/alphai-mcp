# /// script
# requires-python = ">=3.11"
# dependencies = ["langchain[mcp]>=1.4,<2"]
# ///
"""List AlphAI tools with the LangChain MCP adapter (beta)."""

import asyncio
import os

from fastmcp import Client
from langchain.mcp import MCPAdapter


async def main():
    key = os.getenv("ALPHAI_API_KEY")
    if not key:
        raise SystemExit("Set ALPHAI_API_KEY before running this example.")

    async with MCPAdapter(Client("https://mcp.alphai.io/mcp", auth=key)) as adapter:
        for tool in await adapter.list_tools():
            print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())
