# MCP Demo with LangGraph Agent

This demo integrates an MCP (Model Context Protocol) connector into a LangGraph agent.  
It uses a simple math MCP tool to demonstrate invocation and response logging.

## Directory Structure

- math_server.py: MCP server script providing example math tools
- agent_client.py: Agent script connecting to math MCP and logging results
- requirements.txt: Required Python packages

## Steps to Run

### 1. Clone or Create Directory

Place all files in a folder named `mcp_demo`.

### 2. Install Dependencies

Open a terminal in `mcp_demo` and run:
    pip install -r requirements.txt

### 3. Start MCP Math Server

Open Terminal 1 and start math_server:
    python math_server.py

### 4. Run LangGraph Agent Client

Open Terminal 2 and run:
    python agent_client.py

### 5. View Output

Terminal 2 will display/log the MCP agent response to the sample math question.

### 6. Take Screenshot

Capture Terminal 2 output for competition submission.

---

**Troubleshooting:**  
- Ensure `math_server.py` and `agent_client.py` are in the same directory.
- Start the math server before running agent_client.
