# /// script
# requires-python = ">=3.11"
# dependencies = ["openai-agents>=0.30,<1"]
# ///
"""Discover AlphAI tools with the OpenAI Agents SDK without calling a model."""

import asyncio
import os

from agents.mcp import MCPServerStreamableHttp


async def main():
    key = os.getenv("ALPHAI_API_KEY")
    if not key:
        raise SystemExit("Set ALPHAI_API_KEY before running this example.")

    async with MCPServerStreamableHttp(
        name="alphai",
        params={
            "url": "https://mcp.alphai.io/mcp",
            "headers": {"Authorization": f"Bearer {key}"},
        },
    ) as server:
        for tool in await server.list_tools():
            print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())
