---
title: FastMCP
summary: FastMCP, the Python library that turns a function into an MCP server; @mcp.tool writes the card; fastmcp list and fastmcp call. Lecture 12.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# FastMCP

FastMCP is the Python library that turns a function into an MCP server. [Lecture 12 notes, 05](../../raw/lectures/lecture-12-notes.md#05-your-turn)

## Where it came from

- In Lecture 12 the function lived inside `tool_call.py`, where another app can't use it. An MCP server puts it at an address any app can reach. [Lecture 12 notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)
- Install it with `pip install requests python-dotenv fastmcp`. [Lecture 12 notes](../../raw/lectures/lecture-12-notes.md#one-tool-call-then-an-mcp-server)

## How it works

- `mcp = FastMCP("100x curriculum")` makes the server. [Lecture 12 notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)
- `@mcp.tool` writes the card for you, from the function's name, its docstring and its type hint. [Lecture 12 notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)
- `mcp.run(transport="http", port=8000)` puts it at http://localhost:8000/mcp. [Lecture 12 notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)
- The Groq code is gone. The server only runs the function. The app that connects brings the model. [Lecture 12 notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)
- `fastmcp list` asks: what can you do? The card comes back. [Lecture 12 notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)
- `fastmcp call` asks: run this one, with these arguments. The result comes back. [Lecture 12 notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)
- "MCP changes where the function lives. It does not change the function." [Lecture 12 notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)

## In Practice set 3

- Part 2 is done when `fastmcp call` returns the Lecture 12 row from your address on the internet. [Practice set 3, 03](../../raw/practice/lecture-12-practice-set.md#03-part-2-the-mcp-server)

See also: [Lecture 12](../lectures/lecture-12.md), [Tool](tool.md), [MCP](mcp.md)
