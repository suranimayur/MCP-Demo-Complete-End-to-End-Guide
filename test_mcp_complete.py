#!/usr/bin/env python3
"""
Complete MCP Demo Test
This script tests the full MCP workflow to ensure everything works correctly.
"""

import subprocess
import sys
import time
import os

def test_imports():
    """Test that all required imports work"""
    print("🔍 Testing imports...")
    
    try:
        from mcp import ClientSession
        from mcp.client.stdio import stdio_client, StdioServerParameters
        from langchain_mcp_adapters.tools import load_mcp_tools
        from langgraph.prebuilt import create_react_agent
        from langchain_openai import ChatOpenAI
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        return False

def test_mcp_server():
    """Test that the MCP server starts correctly"""
    print("\n🔍 Testing MCP server...")
    
    try:
        # Test the server can import without errors
        result = subprocess.run([
            sys.executable, "-c", 
            "import sys; sys.path.insert(0, 'mcp-demo'); import math_server"
        ], capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print("✓ MCP server imports successfully")
            return True
        else:
            print(f"✗ MCP server import failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"✗ MCP server test failed: {e}")
        return False

def test_client_discovery():
    """Test that the client can discover MCP tools"""
    print("\n🔍 Testing MCP tool discovery...")
    
    # Start the server in background
    server_process = subprocess.Popen([
        sys.executable, "mcp-demo/math_server.py"
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    time.sleep(2)  # Give server time to start
    
    try:
        # Test the client
        result = subprocess.run([
            sys.executable, "-c", '''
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
                mult_result = await tools[1].ainvoke({"a": 4, "b": 6}")
                print(f"add(3,5) = {add_result}, multiply(4,6) = {mult_result}")
                
asyncio.run(test())
'''
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("✓ MCP tool discovery successful")
            print("  Output:", result.stdout.strip())
            return True
        else:
            print(f"✗ MCP tool discovery failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"✗ Client discovery test failed: {e}")
        return False
    finally:
        server_process.terminate()
        server_process.wait()

def main():
    """Run all tests"""
    print("🚀 MCP Demo Test Suite")
    print("=" * 40)
    
    tests = [
        ("Import Test", test_imports),
        ("Server Test", test_mcp_server),
        ("Client Discovery Test", test_client_discovery),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 Running: {test_name}")
        if test_func():
            passed += 1
        else:
            print(f"❌ {test_name} failed")
    
    print("\n" + "=" * 40)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! MCP demo is fully functional.")
        return True
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)