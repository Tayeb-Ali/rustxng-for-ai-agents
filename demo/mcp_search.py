#!/usr/bin/env python3
"""Minimal stdio MCP client: initialize + search, print top results.
This is exactly what an agent does with the rustxng `search` tool."""
import json
import subprocess
import sys

query = " ".join(sys.argv[1:]) or "tokio runtime documentation"
proc = subprocess.Popen(["rustxng", "mcp", "--profile", "standard"],
                        stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                        stderr=subprocess.DEVNULL, text=True)


def send(obj):
    proc.stdin.write(json.dumps(obj) + "\n")
    proc.stdin.flush()


def recv():
    return json.loads(proc.stdout.readline())


send({"jsonrpc": "2.0", "id": 1, "method": "initialize",
      "params": {"protocolVersion": "2025-03-26", "capabilities": {},
                 "clientInfo": {"name": "rustxng-demo", "version": "1"}}})
init = recv()
print("server:", init["result"]["serverInfo"])
print("instructions:", init["result"].get("instructions", "").splitlines()[0])
send({"jsonrpc": "2.0", "method": "notifications/initialized"})
send({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
      "params": {"name": "search", "arguments": {"query": query, "limit": 3}}})
res = recv()
data = res["result"]["structuredContent"]
for r in data["results"]:
    print(f"- {r['title']}\n  {r['url']}")
if data.get("unresponsive_engines"):
    print("unresponsive_engines:", ", ".join(data["unresponsive_engines"]))
proc.stdin.close()
proc.terminate()
