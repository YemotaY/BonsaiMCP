from mcp_server import mcp
import __main__

mcp = __main__.mcp # hack to outsource and seperate tools

@mcp.tool()
def add(a:int,b:int) -> int:
    """ADDS 2 VALUES AND RETURNS THE RESULT"""
    return a+b

@mcp.tool()
def substract(a:int,b:int) -> int:
    """SUBSTRACTS 2 VALUES AND RETURNS THE RESULT"""
    return a-b

@mcp.tool()
def multiply(a:int,b:int) -> int:
    """MULTIPLIES 2 VALUES AND RETURNS THE RESULT"""
    return a*b

@mcp.tool()
def divide(a:int,b:int) -> int:
    """DIVIDES 2 VALUES AND RETURNS THE RESULT"""
    return a/b