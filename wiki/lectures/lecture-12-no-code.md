---
title: Lecture 12, no-code track: Building with tool calling and MCP
summary: Lecture 12, no-code track (Sat 14 Nov 2026): Priya's AI employee for Northwind Goods, eight tools, the card as a contract, the app holds the brakes; the Google Sheets MCP server in Antigravity, order 1051.
updated: 2026-11-27
written_by: Claude (Fable 5.2)
approved_by: Siddhant, 2026-11-27
---

# Lecture 12, no-code track: Building with tool calling and MCP

Lecture 12, "Building with tool calling and MCP", was on Sat 14 Nov 2026, a separate practical. [Sheet, no-code track](../../raw/sheet/no-code-track.md#sat-14-nov-2026--12-building-with-tool-calling-and-mcp)

The room designed an AI employee's eight tools and its limits, then connected a Google Sheet in Antigravity and changed it by asking. [Notes](../../raw/lectures/lecture-12-notes-no-code.md#design-the-tools-first-then-connect-one)

## What happened, in order

- Antigravity breaks a task into steps, then works through them in a cycle: plan, write, run, test, fix. [Notes, 01](../../raw/lectures/lecture-12-notes-no-code.md#01-what-antigravity-does-with-your-task)
- Priya wants an AI employee to run Northwind Goods while she is on leave. "Giving the LLM tools makes it useful. Giving it unlimited access makes it dangerous." [Notes, 02](../../raw/lectures/lecture-12-notes-no-code.md#02-hire-an-ai-employee-what-may-it-do)
- The toolbox has eight tools: four reading tools, one calculating tool, three email tools. `calculate_revenue` is there so the LLM never does the sums itself. Drafting and sending are two tools on purpose. [Notes, 03](../../raw/lectures/lecture-12-notes-no-code.md#03-one-request-eight-tools)
- The card is a contract: name, description, what to pass in, allowed values, what comes back, errors, permission. "The card checks the shape of a request. The server checks whether it is true." [Notes, 04](../../raw/lectures/lecture-12-notes-no-code.md#04-the-card-is-a-contract)
- The LLM decides which tool to use by reading each card's description: what the tool does, when to use it, when not to. "More tools do not make the LLM smarter. A small, clear set does." [Notes, 05](../../raw/lectures/lecture-12-notes-no-code.md#05-the-description-picks-the-tool)
- A call that needs another call's result waits: in sequence. If none needs another's result, the calls go out together: in parallel. [Notes, 06](../../raw/lectures/lecture-12-notes-no-code.md#06-which-calls-wait-which-run-together)
- The app holds the brakes: it limits the number of tool calls, the time and the retries. "The LLM decides what it wants to do. Your app decides whether it is allowed." [Notes, 07](../../raw/lectures/lecture-12-notes-no-code.md#07-your-app-holds-the-brakes)
- In Antigravity (the coding tool), type `install Google Sheets plugin`, sign in with Google, make your own copy of the shared order sheet, share it, paste its link, then ask the shop's questions. [Notes, 08](../../raw/lectures/lecture-12-notes-no-code.md#08-connect-google-sheets-in-antigravity)
- Then Antigravity built one HTML page that edits the sheet through MCP. The sheet had become the database of a small shop app. [Notes, 08](../../raw/lectures/lecture-12-notes-no-code.md#08-connect-google-sheets-in-antigravity)
- The LLM read the server's cards and wrote a request; the server validated it and called the Sheets API. A server offers tools, resources and prompts. [Notes, 09](../../raw/lectures/lecture-12-notes-no-code.md#09-what-the-server-did-for-you)

## Numbers to remember

- Three apps, four services each: twelve connections to build and maintain. Build each connection once, as an MCP server. [Notes, 08](../../raw/lectures/lecture-12-notes-no-code.md#08-connect-google-sheets-in-antigravity)
- The pending orders were 1043, 1045 and 1047. The same tool called three times with the same inputs: the app stops the run. [Notes, 07](../../raw/lectures/lecture-12-notes-no-code.md#07-your-app-holds-the-brakes)
- The mug set order: 123 rupees, pending, order number 1051. Another order's value changed to 12,900. [Notes, 08](../../raw/lectures/lecture-12-notes-no-code.md#08-connect-google-sheets-in-antigravity)

## Words it introduced

- Required field: "A field that must be present in a request, even when its value is empty." [Notes, 09](../../raw/lectures/lecture-12-notes-no-code.md#09-what-the-server-did-for-you)
- Allowed values: "The only values a field may take." [Notes, 09](../../raw/lectures/lecture-12-notes-no-code.md#09-what-the-server-did-for-you)
- Infinite loop: "The LLM repeating the same call with the same inputs and getting nowhere." [Notes, 09](../../raw/lectures/lecture-12-notes-no-code.md#09-what-the-server-did-for-you)
- Local server: "An MCP server that runs on your own machine." Today's Google Sheets server is remote. [Notes, 09](../../raw/lectures/lecture-12-notes-no-code.md#09-what-the-server-did-for-you)

## After the lecture

- Do section 08 tonight on your own copy of the sheet: connect, list the actions, ask two questions, then change one row by asking. [Notes, 10](../../raw/lectures/lecture-12-notes-no-code.md#10-your-turn)
- Then open the Tool Bench with your own Groq key. It shows every message that crosses the wire. [Notes, 10](../../raw/lectures/lecture-12-notes-no-code.md#10-your-turn)

## Pages

- Notes, no-code track: https://100x-curriculum.vercel.app/c8/module-2/lecture-12-building-with-tool-calling-and-mcp/notes-no-code [Notes](../../raw/lectures/lecture-12-notes-no-code.md#design-the-tools-first-then-connect-one)

See also: [Lecture 12, code track](lecture-12.md), [Lecture 11](lecture-11.md), [Tool](../concepts/tool.md), [Tool card](../concepts/tool-card.md), [MCP](../concepts/mcp.md), [Function calling](../concepts/function-calling.md), [Write a tool card against tests](../how-to/write-a-tool-card-against-tests.md)
