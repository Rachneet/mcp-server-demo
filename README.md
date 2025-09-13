# MCP Demo Project

A demonstration of the Model Context Protocol (MCP) using LangChain, LangGraph, and Groq to create an AI agent that can interact with multiple MCP servers for mathematical operations and weather information.

## Overview

This project showcases how to:
- Create MCP servers using FastMCP
- Set up multiple MCP servers (math and weather)
- Use LangChain MCP adapters to connect to multiple servers
- Create a ReAct agent with LangGraph that can use tools from different MCP servers
- Integrate with Groq's language models

## Project Structure

```
mcp_demo/
├── client.py          # Main client that connects to MCP servers and runs the agent
├── mathserver.py      # MCP server providing mathematical operations
├── weather.py         # MCP server providing weather information
├── main.py           # Simple entry point
├── requirements.txt   # Python dependencies
├── pyproject.toml    # Project configuration
└── README.md         # This file
```

## Features

### Math Server (`mathserver.py`)
- **Add**: Add two numbers
- **Multiply**: Multiply two numbers
- Uses stdio transport for communication

### Weather Server (`weather.py`)
- **Get Weather**: Get weather information for a city (mocked data)
- Uses streamable HTTP transport for communication

### Client (`client.py`)
- Connects to both math and weather MCP servers
- Creates a ReAct agent using LangGraph
- Uses Groq's Qwen model for reasoning
- Demonstrates tool usage across multiple servers

## Prerequisites

- Python 3.13+
- Groq API key

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd mcp_demo
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Create a `.env` file in the project root:
```bash
GROQ_API_KEY=your_groq_api_key_here
```

## Usage

### Running the Weather Server

First, start the weather server in a separate terminal:

```bash
python weather.py
```

The weather server will start on `http://localhost:8000/mcp` using streamable HTTP transport.

### Running the Client

In another terminal, run the main client:

```bash
python client.py
```

This will:
1. Connect to both the math server (stdio) and weather server (HTTP)
2. Create a ReAct agent with tools from both servers
3. Ask the agent to solve a math problem: "what's (3 + 5) x 12?"
4. Ask the agent about weather: "what is the weather in California?"

## How It Works

1. **MCP Servers**: The math and weather servers expose tools using FastMCP
2. **Multi-Server Client**: The `MultiServerMCPClient` connects to multiple MCP servers simultaneously
3. **Tool Integration**: Tools from all servers are made available to the LangGraph agent
4. **ReAct Agent**: The agent can reason about which tools to use and how to combine their results
5. **Language Model**: Groq's Qwen model provides the reasoning capabilities

## Dependencies

- `langchain-groq`: Integration with Groq's language models
- `langchain-mcp-adapters`: MCP adapters for LangChain
- `langgraph`: For creating ReAct agents
- `mcp`: Model Context Protocol implementation

## Transport Types

This demo showcases two different MCP transport types:
- **stdio**: Used by the math server for direct process communication
- **streamable-http**: Used by the weather server for HTTP-based communication

## Example Output

When you run the client, you should see output like:

```
Math response: The result of (3 + 5) x 12 is 96.

Weather response: The weather in California is sunny.
```

## Extending the Project

You can extend this project by:
- Adding more tools to existing servers
- Creating new MCP servers for different domains
- Implementing real weather API integration
- Adding more complex mathematical operations
- Creating custom LangGraph workflows

## License

This project is for demonstration purposes. Please check the licenses of the dependencies for production use.
