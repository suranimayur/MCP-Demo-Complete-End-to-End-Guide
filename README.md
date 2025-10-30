# MCP Demo: Complete End-to-End Guide

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://img.shields.io/badge/MCP-v1.19.0-green.svg)](https://spec.modelcontextprotocol.io/)
[![LangGraph](https://img.shields.io/badge/LangGraph-v1.0.2-orange.svg)](https://python.langchain.com/docs/langgraph)

This comprehensive demo showcases **Model Context Protocol (MCP)** integration with LangGraph agents, demonstrating how AI agents can dynamically discover and use external tools via a standardized protocol.

## 🚀 Quick Start

### 1. Test Your Setup First
```bash
python test_client_simple.py
```

### 2. Run the Complete Demo
```bash
# Terminal 1: Start MCP server
python mcp-demo/math_server.py

# Terminal 2: Run agent client
python mcp-demo/agent_client.py
```

## 📚 Documentation

- **[Complete Guide](MCP_COMPLETE_GUIDE.md)** - Comprehensive end-to-end documentation
- **[Quick Reference](MCP_FIXED_README.md)** - Quick setup and troubleshooting

## ✨ Features

- ✅ **No API Key Required** - Works completely offline
- ✅ **Automatic Tool Discovery** - Agents find tools dynamically
- ✅ **Protocol Compliant** - Full MCP specification support
- ✅ **Comprehensive Testing** - Complete test suite included
- ✅ **Error Handling** - Graceful fallback and clear messages

## 🏗️ Architecture

```
┌─────────────┐    stdio     ┌─────────────┐
│  Client     │ ←──────────→ │   Server    │
│ (Agent)     │    MCP       │ (Math Tool) │
└─────────────┘              └─────────────┘
```

## 🧪 Testing

Run the complete test suite:
```bash
python test_mcp_complete.py
```

## 📋 Project Structure

```
MCP-Demo-Complete-End-to-End-Guide/
├── README.md                           # This file
├── MCP_COMPLETE_GUIDE.md              # Comprehensive documentation
├── MCP_FIXED_README.md                # Quick reference guide
├── pyproject.toml                     # Project configuration
├── mcp-demo/                          # Main demo directory
│   ├── math_server.py                # MCP server with math tools
│   ├── agent_client.py               # LangGraph agent with MCP
│   ├── requirements.txt              # Demo dependencies
│   └── README.md                     # Demo documentation
├── test_*.py                         # Test scripts
├── check_*.py                        # Verification scripts
└── .gitignore                       # Git ignore rules
```

## 🔧 Dependencies

- Python 3.13+
- MCP 1.19.0+
- LangGraph 1.0.2+
- LangChain MCP Adapters 0.1.11+

## 📖 What You'll Learn

- How to create an MCP server that exposes tools
- How to build LangGraph agents that discover and use MCP tools
- The complete workflow from server startup to agent tool invocation
- Best practices for MCP integration in AI systems

## 🤝 Contributing

Contributions are welcome! Please read the [complete guide](MCP_COMPLETE_GUIDE.md) for detailed instructions.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Model Context Protocol](https://spec.modelcontextprotocol.io/)
- [LangGraph](https://python.langchain.com/docs/langgraph)
- [FastMCP](https://github.com/langchain-ai/mcp)

---

**Happy building! 🚀**