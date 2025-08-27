# main.py
import asyncio
from mcp.server.fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP(name="Say Hello")

@mcp.tool()
def say_hello(name: str) -> str:
    """Greet a user by name."""
    return f"Hello, {name}!"

async def main():
    """Main function for stdio server."""
    print("Say Hello MCP Server starting (stdio)...", flush=True)
    
    # Run the server with stdio transport
    await mcp.run_stdio()

if __name__ == "__main__":
    asyncio.run(main())