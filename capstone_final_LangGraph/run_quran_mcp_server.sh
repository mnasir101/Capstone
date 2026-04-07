#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_PYTHON="$SCRIPT_DIR/.venv/bin/python"
QURAN_MCP_PORT="${QURAN_MCP_PORT:-8102}"

if [ ! -x "$VENV_PYTHON" ]; then
  echo "Virtual environment not found at $SCRIPT_DIR/.venv"
  echo "Create it first with python3 -m venv .venv and install requirements."
  exit 1
fi

echo "Starting Quran MCP server on http://127.0.0.1:${QURAN_MCP_PORT}/mcp"
exec env FASTMCP_PORT="$QURAN_MCP_PORT" "$VENV_PYTHON" "$SCRIPT_DIR/quran_mcp_server.py"
