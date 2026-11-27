---
title: Host, client, server
summary: The three MCP roles: the AI app, the piece inside it that speaks MCP, and the program next to the data that offers tools. Lecture 11.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Host, client, server

Host, client, server: the AI app; the piece inside it that speaks MCP; the program that offers the tools. [Lecture 11 notes, 13](../../raw/lectures/lecture-11-notes.md#13-tomorrow-lecture-12)

## The three roles

- Host: the AI app Priya uses, such as Claude Desktop, Antigravity, or one you built. It holds the LLM and runs the conversation. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)
- Client: a piece inside the host, one per server. It asks the server which tools it has, carries each request, brings back the result. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)
- Server: the program next to the data. It offers the tools, validates, calls the Sheets API, returns the rows. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)

## "Find all pending orders", end to end

1. Priya asks the host. She knows nothing about APIs or MCP. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)
2. The LLM writes get_orders with status pending. That is function calling. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)
3. The client carries the request to the Google Sheets MCP server. That is MCP. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)
4. The server validates it, calls the Sheets API, and reads six orders. Three are pending. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)
5. The three rows travel back through the client to the host, and the LLM writes the answer. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)

## Common mistake

- Mixing up the roles. The MCP server is not the spreadsheet. The MCP client is not the LLM. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)

See also: [Lecture 11](../lectures/lecture-11.md), [MCP](mcp.md)
