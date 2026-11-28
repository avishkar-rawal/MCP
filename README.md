# MCP Learning

A small Python project for learning how to build and use Model Context Protocol (MCP) servers.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/)

## Setup

```powershell
uv sync
```

To use the interactive Gemini client, create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key
```

## Run

Start the interactive MCP chat:

```powershell
uv run server\client.py
```

Or start the SSE weather server and connect its example client:

```powershell
uv run mcpserver\server.py
```

In another terminal:

```powershell
uv run mcpserver\client-sse.py
```