"""
MCP Math Server Example
----------------------
Implements a simple MCP tool exposing basic math operations (add, multiply).

Run this file as a standalone process. It listens for MCP protocol requests via stdio (used by agent_client.py).
"""

from mcp.server.fastmcp import FastMCP

# Create the MCP server (named 'Math Server')
mcp = FastMCP("Math Server")

@mcp.tool()
def add(a: int, b: int) -> int:
    """
    Adds two integers.
    Params:
        a, b: Numbers to add
    Returns:
        Sum of a and b
    """
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """
    Multiplies two integers.
    Params:
        a, b: Numbers to multiply
    Returns:
        Product of a and b
    """
    return a * b

if __name__ == "__main__":
    # Start the MCP server, listening via stdio for requests
    mcp.run(transport="stdio")
