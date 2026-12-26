# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp>=1.13,<2"]
# ///
"""Read up to three headlines and expand the first one."""

import asyncio
import os

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


async def read(session, name, arguments):
    reply = await session.call_tool(name, arguments)
    if reply.isError or reply.structuredContent is None:
        raise RuntimeError(f"{name} returned no structured data: {reply.content}")
    return reply.structuredContent


async def main():
    key = os.getenv("ALPHAI_API_KEY")
    if not key:
        raise SystemExit("Set ALPHAI_API_KEY before running this example.")

    async with streamablehttp_client(
        "https://mcp.alphai.io/mcp", headers={"Authorization": f"Bearer {key}"}
    ) as (reader, writer, _):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            feed = await read(session, "alphai_trending", {"limit": 3, "detail": "compact"})
            stories = feed["result"]
            if not stories:
                print("No stories met the relevance threshold in the past 48 hours.")
                return

            for story in stories:
                print(f"{story['relevance_score']}/10  {story['title']}")

            article = await read(session, "alphai_article", {"uid": stories[0]["uid"]})
            print(article["summary"], article["url"], sep="\n")


if __name__ == "__main__":
    asyncio.run(main())
