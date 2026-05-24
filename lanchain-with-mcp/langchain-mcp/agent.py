import asyncio
from langchain_core.tools import tool
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from dotenv import load_dotenv
import os

load_dotenv()

# --- Internal tools ---

@tool
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

@tool
def greet(name: str) -> str:
    """Greet a person by name."""
    return f"Hello, {name}! Nice to meet you."

internal_tools = [add, multiply, greet]

MCP_SERVERS = {
    "todo-api": {
        "transport": "streamable_http",
        "url": "http://localhost:8000/mcp",
    }
}

# --- Main ---

async def main():
    questions = [
        "What is 15 + 27?",
        "What is 6 multiplied by 9?",
        "Please greet Alice.",
        "What is the capital of France?",
        "What a have in my todo list?",
        "What is the 7th item in my todo list?",
    ]

    client = MultiServerMCPClient(MCP_SERVERS)
    mcp_tools = await client.get_tools()
    print(f"Got len={len(mcp_tools)} tools from MCP servers.")
    print(f"Got {mcp_tools} tools from MCP servers.")
    all_tools = internal_tools + mcp_tools

    agent = create_agent(model="groq:llama-3.3-70b-versatile", tools=all_tools)

    for question in questions:
        print(f"\nQuestion: {question}")
        result = await agent.ainvoke({"messages": [("human", question)]})
        print(f"Answer: {result['messages'][-1].content}")

if __name__ == "__main__":
    asyncio.run(main())