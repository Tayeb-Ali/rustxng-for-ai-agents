# HTTP mode (optional)

Stdio MCP (the default here) needs no daemon: the agent starts
`rustxng mcp` per session. HTTP mode is for cases stdio can't reach —
remote agents, shared team instances, or REST-only clients.

## 1. Enable the endpoint

The Streamable HTTP MCP endpoint is **off by default** (it grants the same
page-fetching power as `read_page`, so RustXNG makes you opt in).
Create a settings overlay from [`templates/http/settings.toml`](../templates/http/settings.toml):

```toml
[mcp]
http = true
allowed_hosts = []        # empty = loopback only (DNS-rebinding protection)
# auth_token = "long-random-secret"   # REQUIRED for any non-loopback exposure
```

```bash
rustxng --bind 127.0.0.1 --port 29483 -c settings.toml
```

## 2. Verify

```bash
curl -s -X POST 'http://127.0.0.1:29483/mcp' \
  -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"1"}}}'

curl --fail 'http://127.0.0.1:29483/healthz'
curl -sG 'http://127.0.0.1:29483/search' --data-urlencode 'q=tokio runtime' \
  -d format=json -d max_results=5
```

Expect a JSON-RPC result naming tools `search`, `read_page`,
`scrape_page`, `research` after `tools/list`.

## 3. Point an agent at it

OpenCode (remote server; see `templates/http/opencode-remote.json`):

```jsonc
{
  "mcp": {"servers": {"rustxng-remote": {
    "type": "remote",
    "url": "http://127.0.0.1:29483/mcp",
    "oauth": false
    // if auth_token is set: "headers": {"Authorization": "Bearer {env:RUSTXNG_TOKEN}"}
  }}}
}
```

Generic HTTP-capable clients (Gemini CLI `httpUrl`, Cursor/Codex `url`,
Claude Code `--transport http`) use the same endpoint URL.

## 4. REST-only clients

Without MCP, the same daemon serves JSON search/scrape/research at
`/search`, `/scrape`, `/crawl`, `/map`, `/extract`, `/research`
(see RustXNG's docs/openapi.yaml). Note the HTTP API uses `max_results`
where MCP `search` uses `limit`.
