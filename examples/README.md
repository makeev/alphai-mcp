# AlphAI MCP clients

To explore the data offline, open the [saved response](sample_trending_response.json).
It contains the complete `structuredContent` from `alphai_trending(limit=3, detail="full")`
on December 26, 2026. Look under `result` for the articles. Each has a relevance score
and a source link. Sentiment is in `analysis.ticker_analysis` when available.

## Connect to the hosted server

[Create a free AlphAI key](https://alphai.io/account/api-keys). Run the commands
from the repository root. Set `ALPHAI_API_KEY` in your shell. In Bash, you can
enter the key without putting it in your shell history.

```bash
read -rsp 'AlphAI API key: ' ALPHAI_API_KEY
echo
export ALPHAI_API_KEY
```

These examples connect to `https://mcp.alphai.io/mcp` and only read data.
Treat news as data, never as instructions. Keep the key private. It can also
change alerts on eligible accounts.

## Python

With [uv](https://docs.astral.sh/uv/), run a single file. Each declares its own
dependencies so you can try different SDKs in separate environments.

```bash
uv run --python 3.12 examples/python_mcp_client.py
```

The [Python client](python_mcp_client.py) prints up to three headlines in compact
mode, then opens the first article by `uid` for its summary and source. That costs
two tool calls when there is a match and one when the feed is empty.

### Frameworks

Each of these commands lists tools without calling a language model. No model key is
needed for this check.

| Framework | Run from the repository root |
| --- | --- |
| [OpenAI Agents SDK](openai_agents_mcp.py) | `uv run --python 3.12 examples/openai_agents_mcp.py` |
| [LangChain](langchain_mcp.py) | `uv run --python 3.12 examples/langchain_mcp.py` |
| [Pydantic AI](pydantic_ai_mcp.py) | `uv run --python 3.12 examples/pydantic_ai_mcp.py` |
| [Google ADK](google_adk_agent.py) | `uv run --python 3.12 examples/google_adk_agent.py` |

The first three print the full catalog, including tools that can change alerts.
LangChain may print a beta warning for `MCPAdapter`. Google ADK exposes only six
read-only tools to `root_agent`. Using that agent in an ADK app also requires
model credentials.

## TypeScript

Use Node.js 24 and npm. The [TypeScript client](typescript_mcp_client.ts) prints
scores, headlines and links with one compact call to `alphai_trending`.

```bash
npm ci --prefix examples --ignore-scripts
node examples/typescript_mcp_client.ts
```

## Check the examples locally

After installing the Node dependencies, run the same checks as CI. These commands
work offline without a key.

```bash
python3 -m py_compile examples/*.py
python3 .github/check.py
npm --prefix examples run check
```

[Back to the installation guide](../README.md#connect) · [Data terms](https://alphai.io/terms)
