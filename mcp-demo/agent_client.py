"""
LangGraph Agent Client Demo
---------------------------
Connects to math_server.py via MCP protocol and invokes math tools.
Logs/display agent response (for demonstration purposes).

Run this after math_server.py is running in a separate terminal.
"""

import asyncio
import os
from mcp import ClientSession
from mcp.client.stdio import stdio_client
from mcp.client.stdio import StdioServerParameters
from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI

# Check for OpenAI API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    print("Warning: OPENAI_API_KEY not found in environment variables.")
    print("The agent will use a mock approach to demonstrate MCP functionality.")
    USE_MOCK = True
else:
    USE_MOCK = False

# Define how to start the MCP Math Server (must be in same directory)
server_params = StdioServerParameters(
    command="python",
    args=["mcp-demo/math_server.py"],
)

async def run_agent():
    # Start MCP client, connecting to running math_server.py via stdio
    async with stdio_client(server_params) as (read, write):
        # Open MCP session using stdio streams
        async with ClientSession(read, write) as session:
            await session.initialize()  # Handshake/setup
            # Discover all MCP tools (maths)
            tools = await load_mcp_tools(session)
            
            print(f"✓ Discovered {len(tools)} MCP tools:")
            for tool in tools:
                print(f"  - {tool.name}: {tool.description}")
            
            if USE_MOCK:
                # Demo with mock responses to show MCP functionality
                print("\n=== MCP Demo (No API Key Required) ===")
                print("This demonstrates the MCP protocol without requiring external API calls.")
                
                for tool in tools:
                    if tool.name == "add":
                        print(f"\nTesting {tool.name} tool:")
                        result = await tool.ainvoke({"a": 3, "b": 5})
                        print(f"add(3, 5) = {result}")
                    elif tool.name == "multiply":
                        print(f"\nTesting {tool.name} tool:")
                        result = await tool.ainvoke({"a": 4, "b": 6})
                        print(f"multiply(4, 6) = {result}")
                
                # Test the original question
                print(f"\nOriginal question: What is (3 + 5) times 12?")
                print("Manual calculation:")
                add_result = await tools[0].ainvoke({"a": 3, "b": 5})  # add
                multiply_result = await tools[1].ainvoke({"a": add_result, "b": 12})  # multiply
                print(f"Step 1: 3 + 5 = {add_result}")
                print(f"Step 2: {add_result} × 12 = {multiply_result}")
                print(f"Final answer: {multiply_result}")
                
            else:
                # Use actual OpenAI agent if API key is available
                print("\n=== Using OpenAI Agent ===")
                model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
                agent = create_react_agent(model, tools)

                # Example message: uses math MCP tools
                test_message = "What is (3 + 5) times 12?"
                print(f"Sending to agent: {test_message}")
                response = await agent.ainvoke({"messages": [test_message]})

                # Print/log result (for screenshot)
                print(f"Agent MCP Response to '{test_message}':")
                print(response)

if __name__ == "__main__":
    try:
        asyncio.run(run_agent())
    except Exception as e:
        print(f"Error running agent: {e}")
        print("Make sure math_server.py is running first!")
