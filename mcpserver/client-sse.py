
import asyncio

from mcp import ClientSession
from mcp.client.sse import sse_client


async def main():
    """Connect to the weather MCP server and call its tools."""

    server_url = "http://localhost:8000/sse"

    print("Connecting to weather MCP server...")

    async with sse_client(server_url) as (
        read_stream,
        write_stream,
    ):
        async with ClientSession(
            read_stream,
            write_stream,
        ) as session:

            # Initialize the connection
            await session.initialize()

            # List available tools
            tools_result = await session.list_tools()

            print("\nAvailable tools:")

            for tool in tools_result.tools:
                print(f"- {tool.name}: {tool.description}")

            # Call the weather alerts tool
            print("\nFetching weather alerts for California...")

            result = await session.call_tool(
                "get_alerts",
                arguments={"state": "CA"},
            )

            # Print the result
            if result.content:
                for content in result.content:
                    if content.type == "text":
                        print(content.text)
            else:
                print("No result returned from the server.")


if __name__ == "__main__":
    asyncio.run(main())
