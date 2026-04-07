#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_PYTHON="$SCRIPT_DIR/.venv/bin/python"

if [ ! -x "$VENV_PYTHON" ]; then
  echo "Virtual environment not found at $SCRIPT_DIR/.venv"
  echo "Run: python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt"
  exit 1
fi

if [ -z "${FASTMCP_PORT:-}" ]; then
  FASTMCP_PORT="$("$VENV_PYTHON" -c '
import socket

for port in range(8000, 8011):
    with socket.socket() as sock:
        try:
            sock.bind(("127.0.0.1", port))
        except OSError:
            continue
        print(port)
        break
else:
    raise SystemExit("No free port found between 8000 and 8010")
')"
  export FASTMCP_PORT
fi

echo "Starting Qurani.ai MCP Server on http://127.0.0.1:${FASTMCP_PORT}/mcp"
exec "$VENV_PYTHON" "$SCRIPT_DIR/server.py"
