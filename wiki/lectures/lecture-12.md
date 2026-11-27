---
title: Lecture 12: Building with tool calling and MCP
summary: Lecture 12 (Sat 14 Nov 2026, code track notes): tool_call.py and mcp_server.py with Groq and FastMCP; Practice set 3 due before Lecture 13, Fri 20 Nov 2026.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 12: Building with tool calling and MCP

Lecture 12, "Building with tool calling and MCP", was on Sat 14 Nov 2026, a separate practical. Code track tools: Python, Groq, FastMCP. [Code sheet](../../raw/sheet/code-track.md#sat-14-nov-2026--12-building-with-tool-calling-and-mcp)

The no-code track row has the same title and date, tools "[TO NAME]". [No-code sheet](../../raw/sheet/no-code-track.md#sat-14-nov-2026--12-building-with-tool-calling-and-mcp) Replaced on 2026-11-27 by the line below.

The no-code notes name the tools: Antigravity, the Google Sheets MCP server. [No-code, 08](../../raw/lectures/lecture-12-notes-no-code.md#08-connect-google-sheets-in-antigravity)

The notes, overview and practice set are for the code track. [Overview](../../raw/lectures/lecture-12-overview.md) Replaced on 2026-11-27 by the line below.

The no-code track has its own notes. [No-code notes](../../raw/lectures/lecture-12-notes-no-code.md#design-the-tools-first-then-connect-one)

The question: asked which track to choose, the model on its own makes up the answer. Today you write the tool in Python. [Notes](../../raw/lectures/lecture-12-notes.md#one-tool-call-then-an-mcp-server)

## What happened, in order

- 01: A plain Python function, `get_lectures(track)`, reads one track's tab of the curriculum sheet and returns each lecture with its tools. [Notes, 01](../../raw/lectures/lecture-12-notes.md#01-step-1-the-function)
- 02: The model can't see your function. It reads a card: a name, what it does, and what to pass in. The Groq request gets one new field, `tools`. [Notes, 02](../../raw/lectures/lecture-12-notes.md#02-step-1-the-card)
- 03: The model replies with a tool call, not an answer. Your code runs the function and sends the result back until the model stops asking. It asked twice, once per track, and never touched the sheet. [Notes, 03](../../raw/lectures/lecture-12-notes.md#03-step-1-the-tool-call)
- 04: `mcp_server.py` puts the same function at an address any app can reach. `@mcp.tool` writes the card from the name, the docstring and the type hint. `fastmcp list` returns the card; `fastmcp call` runs the tool. [Notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)
- 05: The thing the model was missing in Practice set 1, step 04, is your first tool. [Notes, 05](../../raw/lectures/lecture-12-notes.md#05-your-turn)

## Numbers to remember

- Model: `openai/gpt-oss-120b` on Groq. [Notes, 02](../../raw/lectures/lecture-12-notes.md#02-step-1-the-card)
- A 429 error means wait a minute and run again. [Notes, 02](../../raw/lectures/lecture-12-notes.md#02-step-1-the-card)
- The server runs at http://localhost:8000/mcp. [Notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)

## Words it introduced

- Tool: a function your code runs when the model asks for it. [Notes, 05](../../raw/lectures/lecture-12-notes.md#05-your-turn)
- Card: the description of a tool that the model reads: its name, what it does, and what to pass in. [Notes, 05](../../raw/lectures/lecture-12-notes.md#05-your-turn)
- Tool call: the model's reply naming a tool and what to pass in. A request, not an action. [Notes, 05](../../raw/lectures/lecture-12-notes.md#05-your-turn)
- MCP server: tools at an address, so any app can list them and call them. [Notes, 05](../../raw/lectures/lecture-12-notes.md#05-your-turn)
- FastMCP: the Python library that turns a function into an MCP server. [Notes, 05](../../raw/lectures/lecture-12-notes.md#05-your-turn)

## After the lecture

- Practice set 3, "Write the code behind the bench", code track. Due before Lecture 13, Fri 20 Nov 2026. [Practice set 3](../../raw/practice/lecture-12-practice-set.md#write-the-code-behind-the-bench)
- The repo gives you `get_lecture(number)` and `ask_model(messages, tools)`; the notes used `get_lectures(track)`. [Practice set 3, 01](../../raw/practice/lecture-12-practice-set.md#01-what-you-write)
- Part 1, in `tool_call.py`: six steps. Done when the same file answers a lecture question from the sheet and "What is an API?" on its own. [Practice set 3, 02](../../raw/practice/lecture-12-practice-set.md#02-part-1-the-tool-call)
- Part 2, in `mcp_server.py`: five steps. Done when `fastmcp call` returns the Lecture 12 row from your address on the internet. [Practice set 3, 03](../../raw/practice/lecture-12-practice-set.md#03-part-2-the-mcp-server)
- Then do it once more with your own data. [Practice set 3, 04](../../raw/practice/lecture-12-practice-set.md#04-now-your-own-data)
- Submit on the LMS: the link to your fork, with the five-question table filled in, and your deployed address. [Practice set 3, 05](../../raw/practice/lecture-12-practice-set.md#05-submit-it)

## Pages

- Overview: Tool Bench steps, Practice set 3, done equals. https://100x-curriculum.vercel.app/c8/module-2/lecture-12-building-with-tool-calling-and-mcp/ [Overview](../../raw/lectures/lecture-12-overview.md)
- Notes: the worked example in Python. https://100x-curriculum.vercel.app/c8/module-2/lecture-12-building-with-tool-calling-and-mcp/notes [Notes](../../raw/lectures/lecture-12-notes.md)
- Practice set 3. https://100x-curriculum.vercel.app/c8/module-2/lecture-12-building-with-tool-calling-and-mcp/practice-set [Practice set 3](../../raw/practice/lecture-12-practice-set.md)
- No-code notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-12-building-with-tool-calling-and-mcp/notes-no-code [raw](../../raw/lectures/lecture-12-notes-no-code.md#design-the-tools-first-then-connect-one)

See also: [No-code track](lecture-12-no-code.md), [Tool](../concepts/tool.md), [Tool card](../concepts/tool-card.md), [MCP](../concepts/mcp.md), [FastMCP](../concepts/fastmcp.md), [Practice set 3 steps](../how-to/write-a-tool-call-and-an-mcp-server-in-python.md), [Checklist](../how-to/use-the-lectures-9-to-12-checklist.md)
