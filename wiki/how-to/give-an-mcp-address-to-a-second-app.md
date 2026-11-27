---
title: Give an MCP address to a second app
summary: Lecture 11 Tool Bench: switch the server on, move the card to an MCP server, then paste its address into the second app and ask.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Give an MCP address to a second app

Put the card and the fetch code where the data is, once. Every app needs only the address. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)

## Steps

1. Get a card that passes its tests on the Tool Bench. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
2. Flip By hand to On, so the server runs the loop itself. [Bench notes, 05](../../raw/lectures/lecture-11-bench-notes.md#05-switch-the-server-on)
3. Move the card to the sheet's side (step 5 on the bench). Your server now has to ask for it with `initialize`, `notifications/initialized`, `tools/list` and `tools/call`. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)
4. Ask the same question again: the loop is the same, but the fetch now goes to the sheet's server. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)
5. Copy the address and open the second app. It has never seen your card or your sheet. Paste the address and ask. [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)
6. Watch the wire: the second app shows every message its server sent and got back. [Second app](../../raw/lectures/lecture-11-second-app.md#the-wire-this-apps-server-and-the-mcp-server)
7. Code track: under step 5 the bench prints the same server in Python (FastMCP) and a second app in Python (a FastMCP client). [Bench notes, 06](../../raw/lectures/lecture-11-bench-notes.md#06-move-the-card-mcp)

## Before you share

- Anyone with your address can read what the tool returns, the same as anyone with your sheet link. Share it only where you would share the sheet. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)

See also: [MCP](../concepts/mcp.md), [Host, client, server](../concepts/host-client-server.md), [Lecture 11](../lectures/lecture-11.md)
