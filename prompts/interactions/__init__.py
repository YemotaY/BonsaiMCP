from fastmcp import Context
@mcp.tool
async def ask_name(ctx: Context) -> str:
    """
    Ask the user for their name interactively.
    """

    result = await ctx.elicit(
        message="Enter your name:",
        response_type=str,
    )

    # User submitted a value
    if result.action == "accept":
        name = result.data
        return f"{name}"

    # User explicitly declined
    elif result.action == "decline":
        return "User declined to provide a name."

    # User cancelled the interaction
    else:
        return "Operation cancelled."

