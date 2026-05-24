#!/bin/bash

MCP_URL="http://localhost:8000/mcp"

# 1. Initialize session and capture session ID
echo "=== Initializing session ==="
SESSION=$(curl -s -X POST "$MCP_URL" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -D /dev/stderr \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"curl-debug","version":"1.0"}}}' \
  2>&1 >/dev/null | grep -i mcp-session-id | awk '{print $2}' | tr -d '\r')

echo "Session ID: $SESSION"
echo ""

# 2. List tools
echo "=== Available Tools ==="
curl -s -X POST "$MCP_URL" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "Mcp-Session-Id: $SESSION" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' | sed 's/^data: //' | python3 -m json.tool
echo ""

# 3. Call get_todos
echo "=== Calling get_todos ==="
curl -s -X POST "$MCP_URL" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "Mcp-Session-Id: $SESSION" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_todos","arguments":{}}}' | sed 's/^event: message//' | sed 's/^data: //' | python3 -m json.tool
