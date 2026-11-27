---
title: Execution record
summary: The log of one tool call (tool, arguments, result, status), checked against a verifier written before the run. Lecture 11.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Execution record

The execution record is the log of one tool call: the tool, the arguments, the result and whether it succeeded. [Lecture 11 notes, 13](../../raw/lectures/lecture-11-notes.md#13-tomorrow-lecture-12)

## Where it came from

- Lecture 11: the LLM said "You have 4 pending orders", but the system called get_orders with status pending and got 3 rows. Only the record can show the sentence is wrong. [Lecture 11 notes, 10](../../raw/lectures/lecture-11-notes.md#10-verify-the-record-not-the-sentence)
- A model can write a confident answer when the tool was never called, or when the call failed. So check the record, not the sentence. [Lecture 11 notes, 10](../../raw/lectures/lecture-11-notes.md#10-verify-the-record-not-the-sentence)

## How to use it

- Write the expected record first: which tool, which arguments, which result. Then run and compare. [Lecture 11 notes, 10](../../raw/lectures/lecture-11-notes.md#10-verify-the-record-not-the-sentence)
- That expected record is the verifier, written before the run. [Lecture 11 notes, 13](../../raw/lectures/lecture-11-notes.md#13-tomorrow-lecture-12)
- When an answer is wrong, walk the chain: right tool, right API call, right rows, right final sentence. [Lecture 11 notes, 10](../../raw/lectures/lecture-11-notes.md#10-verify-the-record-not-the-sentence)
- On the Tool Bench, download the log: the call, the arguments, the result and the answer. That log is the proof the tool was called with the right input. [Bench notes, 05](../../raw/lectures/lecture-11-bench-notes.md#05-switch-the-server-on)

## Common mistake

- Verifying what the AI says. "Don't verify what the AI says. Verify what the system did." [Lecture 11 notes, 10](../../raw/lectures/lecture-11-notes.md#10-verify-the-record-not-the-sentence)

See also: [Lecture 11](../lectures/lecture-11.md), [The loop](the-loop.md), [Tool card](tool-card.md)
