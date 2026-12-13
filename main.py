import random
import json
from fastmcp import FastMCP

# Create MCP server instance
mcp = FastMCP(name="Simple Calculator Server")


# TOOL 1: Add two numbers
@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return their sum."""
    return a + b


# TOOL 2: Generate a random number
@mcp.tool()
def random_number(min_value: int, max_value: int) -> int:
    """Generate a random integer between minimum and maximum values."""

    if min_value > max_value:
        raise ValueError("Minimum value cannot exceed maximum value.")

    return random.randint(min_value, max_value)


# RESOURCE: Server information
@mcp.resource("info://server")
def server_info() -> str:
    """Get information about this MCP server."""

    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add_numbers", "random_number"],
        "author": "Your Name"
    }

    return json.dumps(info, indent=2)


# START THE SERVER
if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000
    )
