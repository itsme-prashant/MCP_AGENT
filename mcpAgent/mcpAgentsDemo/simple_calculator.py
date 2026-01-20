from mcp.server.fastmcp import FastMCP

mcp = FastMCP("simple-calculator")

@mcp.tool()
def add_number(a: int, b: int) -> int:
    "Adding two numbers and return the results"
    return int(a) + int(b)

@mcp.tool()
def sub_number(a: int, b: int) -> int:
    "Subtract two numbers and return the results"
    return int(a) - int(b)

@mcp.tool()
def multiply_number(a: int, b: int) -> int:
    "Multply two numbers and return the results"
    return int(a) * int(b)

@mcp.tool()
def divide_number(a: int, b: int) -> int:
    "Divide two numbers and return the results"
    return int(a) * int(b)

if __name__ == "__main__":
    print("Simple Calculator MCP Server is running:")
    mcp.run()
