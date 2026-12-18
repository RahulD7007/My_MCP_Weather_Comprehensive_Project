
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    # Configure MCP server
    server = StdioServerParameters(
        command=r"C:\Users\sambo\.local\bin\uv.exe",
        args=[
            "run",
            "--directory",
            r"C:\Users\sambo\OneDrive\Documents\Desktop\mcp-whether-project",
            "python",
            "server.py"
        ]
    )

    # Connect to MCP server
    async with stdio_client(server) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # List available tools
            tools = await session.list_tools()

            print("Connected to MCP Server!")

            for tool in tools.tools:
                print("Tool:", tool.name)

            # Call weather tool
            result = await session.call_tool(
                "get_weather",
                {"city": "Pune"}
            )

            print("\nWeather Result:")

            for content in result.content:
                if content.type == "text":
                    print(content.text)


asyncio.run(main())