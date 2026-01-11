from fastmcp import FastMCP
app = FastMCP("My MCP Server")
# 加法工具

@app.tool
def add(x: int, y: int) -> int:
    """Add two numbers"""
    return x + y