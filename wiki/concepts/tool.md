---
title: Tool
summary: A tool is a function your code runs when the model asks for it. Named in Lecture 12 with get_lectures(track) on the curriculum sheet.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Tool

A tool is a function your code runs when the model asks for it. [Lecture 12 notes, 05](../../raw/lectures/lecture-12-notes.md#05-your-turn)

## Where it came from

- Asked which track to choose, the model on its own makes up the answer. [Lecture 12 notes](../../raw/lectures/lecture-12-notes.md#one-tool-call-then-an-mcp-server)
- Lecture 12 wrote a plain Python function, `get_lectures(track)`, that reads one track's tab of the curriculum sheet and returns each lecture with its tools. [Lecture 12 notes, 01](../../raw/lectures/lecture-12-notes.md#01-step-1-the-function)
- The function alone has no model: same track in, same list out, every time. [Lecture 12 notes, 01](../../raw/lectures/lecture-12-notes.md#01-step-1-the-function)

## How it is used

- The model can't see your function. It reads a card that describes it: a name, what it does, and what to pass in. [Lecture 12 notes, 02](../../raw/lectures/lecture-12-notes.md#02-step-1-the-card)
- The model replies with a tool call; your code runs the function and sends the result back. [Lecture 12 notes, 03](../../raw/lectures/lecture-12-notes.md#03-step-1-the-tool-call)
- The model never touched the sheet. It wrote a request. Your code did the work. [Lecture 12 notes, 03](../../raw/lectures/lecture-12-notes.md#03-step-1-the-tool-call)
- On an MCP server the function is the same; only where it lives changes. [Lecture 12 notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)
- Your first own tool is the thing the model was missing when you tested one row in Practice set 1, step 04. [Lecture 12 notes, 05](../../raw/lectures/lecture-12-notes.md#05-your-turn)

See also: [Lecture 12](../lectures/lecture-12.md), [FastMCP](fastmcp.md), [Tool card](tool-card.md)
