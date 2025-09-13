from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather-server")

@mcp.tool()
async def get_weather(city: str) -> str:
    """
    Get the weather for a city
    Args:
        city: The city to get the weather for
    Returns:
        The weather for the city
    """

    ## mocking the weather data
    return f"The weather in {city} is sunny"


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",   # tells the server to use standard input and output to run the tool calls
    ) 