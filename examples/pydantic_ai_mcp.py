# /// script
# requires-python = ">=3.11"
# dependencies = ["pydantic-ai-slim[mcp]>=2,<3"]
# ///
"""List AlphAI tools with Pydantic AI."""

import asyncio
import os

from pydantic_ai.mcp import MCPToolset


async def main():
    key = os.getenv("ALPHAI_API_KEY")
    if not key:
        raise SystemExit("Set ALPHAI_API_KEY before running this example.")

    async with MCPToolset(
        "https://mcp.alphai.io/mcp", headers={"Authorization": f"Bearer {key}"}
    ) as server:
        for tool in await server.list_tools():
            print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())
