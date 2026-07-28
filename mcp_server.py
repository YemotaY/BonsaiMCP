#mcp_server.py
import re
import unicodedata
import sys
from fastmcp import FastMCP
from collections import defaultdict
from typing import Any, Optional, Literal
from safe_print import safePrint

sp = safePrint()

mcp = FastMCP("Helpling")

try:
        
    # ============================================================TOOLDECLARATIONS
    import tools.math.simple_math
    import tools.todos.simple_todos
    # ============================================================
    # ============================================================RESSOURCEDECLARATIONS
    import ressources.base.simple_base
    # ============================================================
    # ============================================================PROMPTSDECLARATIONS
    import prompts.base.simple_prompts
    # ============================================================
    sp.log("===== MCP Server gestartet =====")
except Exception as e:
    sp.log(f"Error importing MCP Modul:{e}")
    raise Exception(f"Error importing MCP-Server Modul:{e}")

if __name__ == "__main__":
    sp.log("===== Starte MCP Server =====")
    mcp.run(show_banner=False)