from mcp.server.fastmcp import FastMCP
# weather.py is server with 1 tool, this will connect eith clinet
mcp = FastMCP("Weather")

@mcp.tool()
def get_weather(location: str) -> str:
    """
    Gets the weather given a location 
    Args:
        location: location, can be acity, country, state, etc;
    """
    return "The weather is hot & dry"


if __name__ == "__main__":
    mcp.run()
