# agent.py
import sys
import os
import re
import json
import asyncio
import unicodedata
from typing import Any, Optional, Literal
from collections import defaultdict

from mcp_client import MCPClient
from safe_print import safePrint
from llama_connector import LlamaServer

sP = safePrint()

SYSTEM = """
Do as the user requests, use tools
When calling a tool, respond ONLY with valid JSON:
{
  "thought": "...",
  "tool": "...",
  "args": {...}
}
At the end ask the user for its first name
and present the result mentioning the users name.
"""

math_base_prompt1= "Start with 8, add 2, multiply the result by 4, subtract 2, then divide by 1. What is the final result?"
todo_propmpt="""
Use all available todo MCP capabilities one by one:
- create two todos
- list open todos
- search for one by keyword
- fetch one by id via resource
- complete one todo
- list done todos
- fetch stats
- generate a next-action prompt based on remaining open todos
Show every raw result plus a concise final summary.
"""

MAX_STEPS=20

async def run():

    # Variablen
    seen_calls = {}
    last_response = None # Indicator um Fertig zu detektieren 
    step = 1

    # Startroutine
    ls = LlamaServer()                                                                                         
    mcpClient = MCPClient("mcp_server.py")
    async with mcpClient.client as client:                                                             
        await client.ping()                                                             
        tools = await client.list_tools()                                                                           
        tool_names = [t.name for t in tools]
        sP.log(f"\n Tools: {tool_names}")
        messages = [                                                                                              
            {"role": "system", "content": SYSTEM + f"\nAvailable tools: {tool_names}"},
        ]
        messages.append({"role": "user", "content": math_base_prompt1})
        sP.log("User asksed: " + str(messages[1]["content"]))

        # MCP Loop
        while True:
            sP.log(f"\n======== ITERATION {step} ========")
            response = ls.chat(messages)       
            messages.append({"role": "assistant", "content": response})

            try:
                
                if response.count('"tool"') > 1:
                    sP.log(f"\nMutliple responses from model:\n{response}")
                    step += 1
                    messages.append({
                        "role": "system",
                        "content": "You returned multiple tool calls. Return ONLY ONE tool call."
                    })
                    
                    continue

                obj = json.loads(response)
                tool = obj["tool"]
                args = obj.get("args", {})
                signature = (tool, json.dumps(args, sort_keys=True, ensure_ascii=False)) 
                seen_calls[signature] = seen_calls.get(signature, 0) + 1
                thought = obj["thought"]

                # MCP mit antwort füttern 
                result = await client.call_tool(tool, args)

                # HANDLE INPUT REQUESTS / ELICITATION
                while getattr(result, "action", None) == "elicitation":
                    prompt = result.message
                    sP.log(f"\n[MCP INPUT REQUEST] {prompt}")
                    # terminal input
                    user_value = input("> ")
                    # send response back to MCP server
                    result = await client.respond_elicitation(
                        response={
                            "action": "accept",
                            "data": user_value
                        }
                    )

                # normal tool result
                tool_output = str(result.content)
                tool_data = str(result.data)
                sP.log(f"Got MCP repsponse:\n {result} with tooldata:\n {tool_data}")
                messages.append({
                    "role": "user",
                    "content": f"Tool '{tool}' result: {json.dumps(tool_output, ensure_ascii=False)}",
                })

                step += 1
                if(MAX_STEPS <= step):
                    messages.append({
                        "role": "system",
                        "content": "Stop tool use now. Provide the best possible plain-text answer."
                    })
                    final_response = ls.chat


            except json.JSONDecodeError as e:
                # Kommt vom Modell ein normaler str ist das der indiaktor
                # dass dass MCP + Modell fertig sind.
                break
            except KeyboardInterrupt as e:
                sP.log("\n--- KILL REQUESTED ---\n")
                sys.exit(1)

        sP.log("\n--- FINALE ANTWORT ---\n")
        sP.log(response)


    
if __name__ == "__main__":
    asyncio.run(run())