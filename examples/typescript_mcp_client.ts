import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

async function main() {
  const key = process.env.ALPHAI_API_KEY;
  if (!key) throw new Error("Set ALPHAI_API_KEY before running this example.");

  const client = new Client({ name: "news-reader", version: "1.0.0" });
  const transport = new StreamableHTTPClientTransport(
    new URL("https://mcp.alphai.io/mcp"),
    { requestInit: { headers: { Authorization: `Bearer ${key}` } } },
  );
  try {
    await client.connect(transport);
    const reply = await client.callTool({
      name: "alphai_trending",
      arguments: { limit: 3, detail: "compact" },
    });
    if (reply.isError) throw new Error(JSON.stringify(reply.content));

    const data = reply.structuredContent;
    if (!data || typeof data !== "object" || !("result" in data)) {
      throw new Error("Missing structured result.");
    }
    const stories = data.result;
    if (!Array.isArray(stories)) throw new Error("Expected an array of stories.");
    if (!stories.length) console.log("No stories met the relevance threshold.");
    for (const story of stories) {
      console.log(`${story.relevance_score}/10  ${story.title}\n${story.url}`);
    }
  } finally {
    await client.close();
  }
}

main().catch((error: unknown) => {
  console.error(error instanceof Error ? error.message : "The MCP request failed.");
  process.exitCode = 1;
});
