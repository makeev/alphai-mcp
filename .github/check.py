"""Offline checks for the catalog, local Markdown links and example data."""

import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
# Include new files during local checks, excluding node_modules and bytecode.
files = subprocess.check_output(
    ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT
)
for filename in files.decode().split("\0"):
    if not filename:
        continue
    path = ROOT / filename
    data = path.read_bytes()
    if re.search(rb"ak_live_[A-Za-z0-9_-]{16,}", data):
        raise SystemExit(f"Possible AlphAI key in {filename}")
    if path.suffix == ".json":
        json.loads(data)
    if path.suffix != ".md":
        continue

    markdown = data.decode()
    for block in re.findall(r"^```json\n(.*?)^```", markdown, re.M | re.S):
        json.loads(block)
    for href in re.findall(r"\]\(([^)]+)\)", markdown):
        url = urlsplit(href)
        if url.scheme or url.netloc:
            continue
        target = (path.parent / unquote(url.path)).resolve() if url.path else path
        if not target.is_relative_to(ROOT) or not target.exists():
            raise SystemExit(f"Broken local link in {filename}: {href}")
        if url.fragment and target.suffix == ".md":
            headings = re.findall(r"^#+ (.+)$", target.read_text(), re.M)
            anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
            if unquote(url.fragment) not in anchors:
                raise SystemExit(f"Broken heading link in {filename}: {href}")

readme = (ROOT / "README.md").read_text()
section = readme.partition("\n## Tools (22)\n")[2].partition("\n#")[0]
tools = re.findall(r"^- `(\w+)` - .+$", section, re.M)
if len(tools) != 22 or len(set(tools)) != 22:
    raise SystemExit("Expected 22 distinct catalog entries, one tool per line.")

sample = json.loads((ROOT / "examples/sample_trending_response.json").read_text())
excerpt = json.loads(re.search(r"```json\n(.*?)\n```", readme, re.S)[1])
if len(sample["result"]) != 3:
    raise SystemExit("Expected the three articles shown in the README.")
item = sample["result"][0]
for key in excerpt:
    if key != "analysis" and excerpt[key] != item[key]:
        raise SystemExit(f"README excerpt differs from the sample at {key}")
sentiments = [
    {"ticker": entry["ticker"], "sentiment": entry["sentiment"]}
    for entry in item["analysis"]["ticker_analysis"]
]
if excerpt["analysis"]["ticker_analysis"] != sentiments:
    raise SystemExit("README sentiment differs from the sample.")
