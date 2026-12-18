"""MCP stdio client for the local Open-Meteo weather server."""

import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

PROJECT_DIR = Path(__file__).resolve().parent
SERVER_SCRIPT = PROJECT_DIR / "server.py"


async def main() -> None:
    """Start the local MCP server, list its tools, and query Pune weather."""
    if not SERVER_SCRIPT.is_file():
        raise FileNotFoundError(f"MCP server script not found: {SERVER_SCRIPT}")

    # Use the same Python interpreter/environment that runs this client.
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_SCRIPT)],
        cwd=str(PROJECT_DIR),
    )

    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            tool_response = await session.list_tools()
            print("Available MCP tools:")
            for tool in tool_response.tools:
                print(f"- {tool.name}: {tool.description or 'No description'}")

            print("\nWeather for Pune:")
            result = await session.call_tool(
                "get_weather",
                arguments={"city": "Pune"},
            )

            if result.isError:
                print("The MCP tool returned an error:")

            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)
                else:
                    print(item)

            # Some MCP tools return structured content in addition to text.
            if getattr(result, "structuredContent", None) is not None:
                print(result.structuredContent)


if __name__ == "__main__":
    asyncio.run(main())
