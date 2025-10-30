#!/usr/bin/env python3
"""Check installed packages and versions"""

packages = [
    'mcp',
    'langchain_mcp_adapters', 
    'langgraph',
    'langchain',
    'langchain_openai'
]

for pkg in packages:
    try:
        mod = __import__(pkg)
        version = getattr(mod, '__version__', 'unknown')
        print(f"{pkg}: {version}")
    except ImportError:
        print(f"{pkg}: NOT INSTALLED")