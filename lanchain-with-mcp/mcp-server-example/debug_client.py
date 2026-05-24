import asyncio
from mcp.client.streamable_http import streamable_http_client
from mcp import ClientSession

MCP_SERVER_URL = "http://localhost:8000/mcp"

async def main():
    async with streamable_http_client(MCP_SERVER_URL) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("Session initialized\n")

            # List all available tools
            tools_result = await session.list_tools()
            print("=== Available Tools ===")
            for tool in tools_result.tools:
                print(f"  - {tool.name}: {tool.description}")
            print()

            # Call get_todos
            print("=== Calling get_todos ===")
            result = await session.call_tool("get_todos", {})
            print(result.structuredContent['result'])

            # Call get_todos_by_id
            print("=== Calling get_todos_by_id ===")
            result = await session.call_tool("get_todo_by_id", {"id": 2})
            print(result.structuredContent['result'])


if __name__ == "__main__":
    asyncio.run(main())
