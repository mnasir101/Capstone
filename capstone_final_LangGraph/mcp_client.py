import anyio
from mcp.client.session import ClientSession
from mcp.client.streamable_http import streamable_http_client


class QuranMCPClient:
    def __init__(self, server_url: str):
        self.server_url = server_url

    def call_tool(self, tool_name: str, arguments: dict | None = None) -> str:
        return anyio.run(self._call_tool, tool_name, arguments or {})

    async def _call_tool(self, tool_name: str, arguments: dict) -> str:
        async with streamable_http_client(self.server_url) as streams:
            read_stream, write_stream, _ = streams
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                result = await session.call_tool(tool_name, arguments)
                is_error = getattr(
                    result, "is_error", getattr(result, "isError", False)
                )
                if is_error:
                    raise RuntimeError(f"MCP tool error from {tool_name}")
                structured_content = getattr(
                    result,
                    "structured_content",
                    getattr(result, "structuredContent", None),
                )
                if (
                    structured_content
                    and "result" in structured_content
                ):
                    return structured_content["result"]
                if result.content:
                    first = result.content[0]
                    if hasattr(first, "text"):
                        return first.text
                return str(result)
