#!/usr/bin/env python3
"""Test MCP client imports"""

try:
    from mcp.client.stdio import stdio_client, StdioServerParameters
    print("✓ MCP stdio imports successful")
except ImportError as e:
    print(f"✗ MCP stdio import failed: {e}")

try:
    from mcp import ClientSession
    print("✓ ClientSession import successful")
except ImportError as e:
    print(f"✗ ClientSession import failed: {e}")

try:
    from langchain_mcp_adapters.tools import load_mcp_tools
    print("✓ load_mcp_tools import successful")
except ImportError as e:
    print(f"✗ load_mcp_tools import failed: {e}")

try:
    from langgraph.prebuilt import create_react_agent
    print("✓ create_react_agent import successful")
except ImportError as e:
    print(f"✗ create_react_agent import failed: {e}")

try:
    from langchain_openai import ChatOpenAI
    print("✓ ChatOpenAI import successful")
except ImportError as e:
    print(f"✗ ChatOpenAI import failed: {e}")