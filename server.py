import os
from mcp.server import MCPServer

mcp = MCPServer(
    "real-shot-bot",
    version="0.1.0",
    description="Private MCP backend for Real Shot Bot.",
    instructions=(
        "This is the Real Shot Bot MCP test server. "
        "Use the connection_test tool only to verify that the server is reachable."
    ),
)

@mcp.tool()
def connection_test(message: str = "hello") -> str:
    """Verify that the Real Shot Bot MCP server is connected and responding."""
    return f"Real Shot Bot MCP is connected. You sent: {message}"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=port,
        stateless_http=True,
        json_response=True,
    )
