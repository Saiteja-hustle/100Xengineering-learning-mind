---
title: MCP (Model Context Protocol)
summary: MCP, one standard way for AI apps to find and call tools on any server: initialize, tools/list, tools/call. Lecture 11; MCP server, USB-C analogy.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# MCP (Model Context Protocol)

MCP, the Model Context Protocol, is one standard way for an AI app to find out what a server can do and ask for it. Like USB-C: one port, many devices. [Lecture 11 notes, 11](../../raw/lectures/lecture-11-notes.md#11-mcp-one-standard-for-every-tool)

## Where it came from

- Lecture 11: Priya wants Gmail, Slack and Supabase too. Each has its own way to connect, and a second AI app would rebuild all of them. That is the integration problem. [Lecture 11 notes, 11](../../raw/lectures/lecture-11-notes.md#11-mcp-one-standard-for-every-tool)
- On the Tool Bench a second app wants your tool. Step 5 moves the card to the sheet's side, and your server has to ask for it. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)

## The four messages

- `initialize`: Hello. Here is who I am. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)
- `notifications/initialized`: I'm ready. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)
- `tools/list`: What can you do? Your card comes back. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)
- `tools/call`: Run this, whenever the LLM asks. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)
- Any app that speaks them can use any MCP server, whatever the tool. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)

## MCP server

- A server that keeps tools next to the data and answers `tools/list` and `tools/call` for any app. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)
- The MCP server is not the spreadsheet. The MCP client is not the LLM. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)

## What it is not

- MCP does not replace APIs. It is a layer over them. [Lecture 11 notes, 11](../../raw/lectures/lecture-11-notes.md#11-mcp-one-standard-for-every-tool)
- MCP does not replace function calling. The LLM still asks. MCP carries the request. [Lecture 11 notes, 11](../../raw/lectures/lecture-11-notes.md#11-mcp-one-standard-for-every-tool)
- None of API, function calling and MCP makes the answer correct. You still verify. [Lecture 11 notes, 11](../../raw/lectures/lecture-11-notes.md#11-mcp-one-standard-for-every-tool)
- In the building: the API is the door, function calling is asking for the door to be opened, MCP is the standard hallway to every door. [Lecture 11 notes, 11](../../raw/lectures/lecture-11-notes.md#11-mcp-one-standard-for-every-tool)
- Tool calling is the LLM asking. MCP is where the tool lives, so that any app can ask. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)
- The value grows with other people's servers. [Lecture 11 notes, 11](../../raw/lectures/lecture-11-notes.md#11-mcp-one-standard-for-every-tool)

See also: [Lecture 11](../lectures/lecture-11.md), [Host, client, server](host-client-server.md), [Tool card](tool-card.md), [Protocol](protocol.md), [API](api.md)
