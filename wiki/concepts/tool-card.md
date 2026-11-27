---
title: Tool card
summary: The description of one tool (name, when to use it, what it needs), the only thing the LLM knows about a tool. Lecture 11 Tool Bench.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Tool card

A tool card is the description of one tool: its name, when to use it, and what it needs. The LLM reads only this. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)

## Where it came from

- Lecture 11's Tool Bench gave the LLM the question "When is Lecture 12 of 100xEngineers Cohort 8, and what is it about?" plus a ready-made tool card; instead of answering, the LLM sent back a request. [Bench notes, 03](../../raw/lectures/lecture-11-bench-notes.md#03-carry-one-tool-call-by-hand)
- The bench card has three plain fields: Name, Use it when, It needs. The server sends them to the LLM as JSON: name, description, parameters. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- The notes call the same contract the tool schema: name, description, parameters, required fields, types. [Lecture 11 notes, 08](../../raw/lectures/lecture-11-notes.md#08-the-tool-schema)

## What it is for

- The LLM picks tools by reading the description. [Lecture 11 notes, 08](../../raw/lectures/lecture-11-notes.md#08-the-tool-schema)
- A tool card is an interface written in English: a common language plus rules, as in Lecture 2. The tests are how you know it holds. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- Move the card next to the data and any app can use it with one address: that is MCP. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)

## How well cards scored

- Empty card: 3 out of 5 tests passed. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- "Gets a lecture by number": 4 or 5. It calls the tool for the CS50 question too. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- A card that says what it returns, when to use it, when not to, and what the number is: 5, every run. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)

## Common mistakes

- Writing the card before marking what each question should do. Mark the tests first. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- Trusting the card alone. The schema is like a form; the server still checks what was filled in before it runs anything. [Lecture 11 notes, 08](../../raw/lectures/lecture-11-notes.md#08-the-tool-schema)
- Expecting wording to fix everything. Some routing no wording fixes reliably; then the server has to check. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)

See also: [Lecture 11](../lectures/lecture-11.md), [MCP](mcp.md), [Write a tool card against tests](../how-to/write-a-tool-card-against-tests.md), [Interface](interface.md)
