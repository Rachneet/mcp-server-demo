from mcp.server.fastmcp import FastMCP

mcp = FastMCP("math-server")   


@mcp.tool()
def add(a: int, b: int) -> int:
    """
    Add two numbers
    Args:
        a: First number
        b: Second number
    Returns:
        Sum of the two numbers
    """
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """
    Multiply two numbers
    Args:
        a: First number
        b: Second number
    Returns:
        Product of the two numbers
    """
    return a * b


if __name__ == "__main__":
    mcp.run(
        transport="stdio",   # tells the server to use standard input and output to run the tool calls
    )