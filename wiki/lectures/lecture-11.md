---
title: Lecture 11: Tool calling and MCP
summary: Lecture 11 (Fri 13 Nov 2026, both tracks): Priya's sheet, tool schema, errors, execution record, MCP, host/client/server; Tool Bench card scores 3, 4 or 5, 5 of 5.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 11: Tool calling and MCP

Lecture 11, "Tool calling and MCP", was on Fri 13 Nov 2026 for both tracks, a combined practical (Tool Bench, Groq). [Sheet, Lecture 11](../../raw/sheet/code-track.md#fri-13-nov-2026--11-tool-calling-and-mcp)

It asked how an LLM can use one shop's Google Sheet: the model asks for an action, a deterministic server executes it, the verifier proves what happened. [Lecture 11 overview](../../raw/lectures/lecture-11-overview.md#tool-calling-and-mcp-part-2)

## What happened, in order

- 01: Four layers; the lecture was Protocol and Tooling. [Lecture 11 notes, 01](../../raw/lectures/lecture-11-notes.md#01-where-tools-and-mcp-sit)
- 02: The question reused from Lecture 10, "Which execution track should I choose in 100x?": the LLM fills gaps. [Lecture 11 notes, 02](../../raw/lectures/lecture-11-notes.md#02-from-lecture-10-the-llm-fills-gaps)
- 03: Priya's shop: pasting the sheet is repetitive, error-prone, stale and doesn't scale. [Lecture 11 notes, 03](../../raw/lectures/lecture-11-notes.md#03-priyas-shop-the-paste-problem)
- 04: The rule: revenue counts every order except cancelled ones. Golden pair: the kettle, 4,980. [Lecture 11 notes, 04](../../raw/lectures/lecture-11-notes.md#04-the-sheet-and-its-one-rule)
- 05: Only the question, the instruction and the data reach the LLM. [Lecture 11 notes, 05](../../raw/lectures/lecture-11-notes.md#05-what-reaches-the-llm)
- 06: The server is the bridge. [Lecture 11 notes, 06](../../raw/lectures/lecture-11-notes.md#06-the-server-is-the-bridge)
- 07: Function calling: send, decide, request, execute, return, answer. [Lecture 11 notes, 07](../../raw/lectures/lecture-11-notes.md#07-function-calling-the-llm-asks)
- 08: The tool schema has five parts: name, description, parameters, required, types. [Lecture 11 notes, 08](../../raw/lectures/lecture-11-notes.md#08-the-tool-schema)
- 09: 400, 401, 404, 500 and an empty result each need a different message. [Lecture 11 notes, 09](../../raw/lectures/lecture-11-notes.md#09-when-the-tool-fails)
- 10: Verify the execution record, not the sentence. [Lecture 11 notes, 10](../../raw/lectures/lecture-11-notes.md#10-verify-the-record-not-the-sentence)
- 11: MCP, one standard for every tool. [Lecture 11 notes, 11](../../raw/lectures/lecture-11-notes.md#11-mcp-one-standard-for-every-tool)
- 12: Host, client, server, end to end. [Lecture 11 notes, 12](../../raw/lectures/lecture-11-notes.md#12-host-client-server)
- 13: Five steps for Lecture 12. [Lecture 11 notes, 13](../../raw/lectures/lecture-11-notes.md#13-tomorrow-lecture-12)

## Numbers to remember

- The Lecture 10 question scored 1 out of 10 with no context, 5 with a short description, 7 with the full curriculum; it still named Zapier. [Lecture 11 notes, 02](../../raw/lectures/lecture-11-notes.md#02-from-lecture-10-the-llm-fills-gaps)
- Priya copies 40 rows; the new order is on row 41. [Lecture 11 notes, 03](../../raw/lectures/lecture-11-notes.md#03-priyas-shop-the-paste-problem)
- Order 1046, a kettle, is cancelled and left out of revenue. [Lecture 11 notes, 04](../../raw/lectures/lecture-11-notes.md#04-the-sheet-and-its-one-rule)
- Revenue: Kettle 4,980, Mug set 3,960, Linen 3,870, Oak board 1,890. [Lecture 11 notes, 04](../../raw/lectures/lecture-11-notes.md#04-the-sheet-and-its-one-rule)
- Tool card tests passed out of 5: empty card 3; "Gets a lecture by number" 4 or 5; the full card 5, every run. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- The loop runs up to three rounds. [Bench notes, 05](../../raw/lectures/lecture-11-bench-notes.md#05-switch-the-server-on)
- The whole bench costs about 35 calls. [Bench notes, 01](../../raw/lectures/lecture-11-bench-notes.md#01-the-bench)

## Words it introduced

- Source of truth: where the real records live. Deterministic bridge: the server between the LLM and the data. Also host, client, server and A2A. [Lecture 11 notes, 13](../../raw/lectures/lecture-11-notes.md#13-tomorrow-lecture-12)
- Context window: everything the LLM can see while answering. Tool schema: name, description, parameters, required fields, types. [Lecture 11 notes, 13](../../raw/lectures/lecture-11-notes.md#13-tomorrow-lecture-12)
- Execution record: the tool, the arguments, the result and whether it succeeded. Verifier: the expected record, written before the run. [Lecture 11 notes, 13](../../raw/lectures/lecture-11-notes.md#13-tomorrow-lecture-12)
- Tool card, tool call, tool result, the loop, the wire, MCP server, MCP. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)

## After the lecture

- Make one tool call by hand on the Tool Bench, then turn it into an MCP server. [Lecture 11 overview](../../raw/lectures/lecture-11-overview.md#try-it-yourself)
- Repeat it on your Practice set 1 sheet. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)
- Next, Lecture 12: connect a Google Sheets MCP server in Antigravity. [Lecture 11 notes, 13](../../raw/lectures/lecture-11-notes.md#13-tomorrow-lecture-12)

## Pages

- Overview: https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/ [Lecture 11 overview](../../raw/lectures/lecture-11-overview.md)
- Notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/notes [Lecture 11 notes](../../raw/lectures/lecture-11-notes.md)
- Tool Bench notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/bench-notes [Bench notes](../../raw/lectures/lecture-11-bench-notes.md)
- Second app, to paste an MCP address: https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/second-app [Second app](../../raw/lectures/lecture-11-second-app.md)

See also: [Tool card](../concepts/tool-card.md), [MCP](../concepts/mcp.md), [Execution record](../concepts/execution-record.md), [The loop](../concepts/the-loop.md), [Host, client, server](../concepts/host-client-server.md)
