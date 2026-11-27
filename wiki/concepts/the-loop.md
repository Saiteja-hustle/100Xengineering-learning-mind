---
title: The loop
summary: The server repeating model call, tool run, hand back, until the LLM answers or the server stops it; up to three rounds on the Tool Bench. Lecture 11.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# The loop

The loop is the server repeating model call, tool run, hand back, until the LLM answers or the server stops it. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)

## Where it came from

- Lecture 11's Tool Bench: first you carry one tool call by hand. The LLM writes a request and stops; you press Run, and the server fetches row 12. [Bench notes, 03](../../raw/lectures/lecture-11-bench-notes.md#03-carry-one-tool-call-by-hand)
- Then you flip By hand to On. Every button you pressed is now a rule in the server. [Bench notes, 05](../../raw/lectures/lecture-11-bench-notes.md#05-switch-the-server-on)
- The notes give the same steps as send, decide, request, execute, return, answer. [Lecture 11 notes, 07](../../raw/lectures/lecture-11-notes.md#07-function-calling-the-llm-asks)

## How it runs

- The server sends the card, runs whatever the LLM asks for, hands back the result, and repeats until the LLM answers, up to three rounds. [Bench notes, 05](../../raw/lectures/lecture-11-bench-notes.md#05-switch-the-server-on)
- The server decides when the loop stops. [Bench notes, 05](../../raw/lectures/lecture-11-bench-notes.md#05-switch-the-server-on)
- The result goes back in a message with `"role": "tool"`, with the whole conversation again. [Bench notes, 03](../../raw/lectures/lecture-11-bench-notes.md#03-carry-one-tool-call-by-hand)
- Try Lecture 40: the server returns an error, and the LLM passes that on instead of inventing one. [Bench notes, 05](../../raw/lectures/lecture-11-bench-notes.md#05-switch-the-server-on)
- The code track gets the loop in Python with its own card in it. [Bench notes, 05](../../raw/lectures/lecture-11-bench-notes.md#05-switch-the-server-on)

## Common mistake

- Expecting the same output every time. It predicts, so it can wobble: sometimes it answers without asking, or writes a call Groq can't read. Ask again. [Bench notes, 03](../../raw/lectures/lecture-11-bench-notes.md#03-carry-one-tool-call-by-hand)

See also: [Lecture 11](../lectures/lecture-11.md), [Execution record](execution-record.md), [Tool card](tool-card.md)
