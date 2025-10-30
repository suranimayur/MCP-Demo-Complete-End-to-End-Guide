import asyncio
import sys
import os
sys.path.insert(0, "mcp-demo")

async def test():
    from mcp import ClientSession
    from mcp.client.stdio import stdio_client, StdioServerParameters
    from langchain_mcp_adapters.tools import load_mcp_tools
    
    server_params = StdioServerParameters(
        command="python",
        args=["mcp-demo/math_server.py"],
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            print(f"Discovered {len(tools)} tools: {[t.name for t in tools]}")
            
            # Test a tool call
            if len(tools) >= 2:
                add_result = await tools[0].ainvoke({"a": 3, "b": 5})
                mult_result = await tools[1].ainvoke({"a": 4, "b": 6})
                print(f"add(3,5) = {add_result}, multiply(4,6) = {mult_result}")
                
asyncio.run(test())