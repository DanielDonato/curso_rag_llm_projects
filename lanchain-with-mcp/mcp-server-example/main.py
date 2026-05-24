import httpx
from pydantic import BaseModel
from mcp.server.fastmcp import FastMCP

mcp = FastMCP()

# Constants
NWS_API_BASE = "https://jsonplaceholder.typicode.com"

class Todo(BaseModel):
    userId: int
    id: int
    title: str
    completed: bool


async def make_todo_request() -> list[Todo]:
    """Make a request to the API to get todos with proper error handling."""
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{NWS_API_BASE}/todos")
            response.raise_for_status()
            return [Todo(**item) for item in response.json()]
        except Exception as e:
            print(e)
            print("Error making request to API")
            return []

async def make_todo_request_by_id(id: int) -> Todo | None:
    """Make a request to the API to get todos with proper error handling."""
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{NWS_API_BASE}/todos/{id}")
            response.raise_for_status()
            return Todo(**response.json())
        except Exception as e:
            print(e)
            print("Error making request to API")
            return None


@mcp.tool()
async def get_todos() -> list[Todo]:
    """Get all todos from the API."""
    return await make_todo_request()

@mcp.tool()
async def get_todo_by_id(id: int) -> Todo | None:
    """Get all todos from the API by id."""
    return await make_todo_request_by_id(id)

def main():
    # --- Transport options ---
    #
    # "stdio"
    #   Communicates over standard input/output (stdin/stdout).
    #   Used when an MCP host (e.g. Claude Desktop, Claude Code) launches this
    #   script as a child process and speaks the MCP protocol directly through
    #   the process pipes. Not reachable from curl or any HTTP client.
    #   Example: mcp.run(transport="stdio")
    #
    # "streamable-http"
    #   Starts an HTTP server (default: http://localhost:8000/mcp).
    #   Clients send JSON-RPC 2.0 POST requests; the server may respond with
    #   plain JSON or a Server-Sent Events stream for long-running operations.
    #   This is what makes the server reachable via curl or a browser.
    #   Example: mcp.run(transport="streamable-http", host="0.0.0.0", port=8080)
    #
    mcp.run(transport="streamable-http")

if __name__ == "__main__":
    main()
