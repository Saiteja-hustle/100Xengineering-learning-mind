---
title: Write a tool call and an MCP server in Python (Practice set 3)
summary: Practice set 3 steps (code track, Lecture 12): fork c8-tools, six steps in tool_call.py, five in mcp_server.py, deploy, submit on the LMS.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Write a tool call and an MCP server in Python (Practice set 3)

Practice set 3, "Write the code behind the bench": write the code behind each Tool Bench button, on the course sheet, then put the tool on the internet. Due before Lecture 13, Fri 20 Nov 2026. [Practice set 3](../../raw/practice/lecture-12-practice-set.md#write-the-code-behind-the-bench)

## You need

- Your Groq key from the bench (lost it? make a new one at console.groq.com/keys), Python, and your GitHub account. [Lecture 12 overview](../../raw/lectures/lecture-12-overview.md#you-need)
- Every step is in the c8-tools repo README. [Practice set 3](../../raw/practice/lecture-12-practice-set.md#write-the-code-behind-the-bench)

## Set up

1. Fork the repo, install, add your Groq key. [Practice set 3, 01](../../raw/practice/lecture-12-practice-set.md#01-what-you-write)
2. Given to you: `get_lecture(number)` (the sheet) and `ask_model(messages, tools)` (the model). [Practice set 3, 01](../../raw/practice/lecture-12-practice-set.md#01-what-you-write)

## Part 1: the tool call, in tool_call.py

Run it after every step. [Practice set 3, 02](../../raw/practice/lecture-12-practice-set.md#02-part-1-the-tool-call)

1. Ask without a card. [Practice set 3, 02](../../raw/practice/lecture-12-practice-set.md#02-part-1-the-tool-call)
2. Write the card. [Practice set 3, 02](../../raw/practice/lecture-12-practice-set.md#02-part-1-the-tool-call)
3. Run the request. [Practice set 3, 02](../../raw/practice/lecture-12-practice-set.md#02-part-1-the-tool-call)
4. Hand the row back. [Practice set 3, 02](../../raw/practice/lecture-12-practice-set.md#02-part-1-the-tool-call)
5. Let your code carry it. [Practice set 3, 02](../../raw/practice/lecture-12-practice-set.md#02-part-1-the-tool-call)
6. Test the card. Done when the same file answers a lecture question from the sheet and "What is an API?" on its own. [Practice set 3, 02](../../raw/practice/lecture-12-practice-set.md#02-part-1-the-tool-call)

## Part 2: the MCP server, in mcp_server.py

1. Move the function. [Practice set 3, 03](../../raw/practice/lecture-12-practice-set.md#03-part-2-the-mcp-server)
2. Write the card into the function. [Practice set 3, 03](../../raw/practice/lecture-12-practice-set.md#03-part-2-the-mcp-server)
3. Switch it on. [Practice set 3, 03](../../raw/practice/lecture-12-practice-set.md#03-part-2-the-mcp-server)
4. Put it on the internet. [Practice set 3, 03](../../raw/practice/lecture-12-practice-set.md#03-part-2-the-mcp-server)
5. Call it from anywhere. Done when `fastmcp call` returns the Lecture 12 row from your address on the internet. [Practice set 3, 03](../../raw/practice/lecture-12-practice-set.md#03-part-2-the-mcp-server)

## Then

1. Do it once more with your own Google Sheet, a CSV file, a Supabase table, or an API from this course: your function, your card, your five questions. [Practice set 3, 04](../../raw/practice/lecture-12-practice-set.md#04-now-your-own-data)
2. Submit on the LMS the link to your fork, with the five-question table filled in, and your deployed address. They are gone through in the office hour. [Practice set 3, 05](../../raw/practice/lecture-12-practice-set.md#05-submit-it)

## If it fails

- A 429 means wait a minute and run again. [Lecture 12 notes, 02](../../raw/lectures/lecture-12-notes.md#02-step-1-the-card)
- To test a server locally, run it in one terminal and use `fastmcp list` and `fastmcp call` in a second. [Lecture 12 notes, 04](../../raw/lectures/lecture-12-notes.md#04-step-2-the-mcp-server)

See also: [Lecture 12](../lectures/lecture-12.md), [FastMCP](../concepts/fastmcp.md), [Tool](../concepts/tool.md)
