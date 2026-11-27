---
title: Retrieval-augmented generation (RAG)
summary: RAG: retrieve, augment, generate. Derived in Lecture 13 from the tool call; plain tool call vs RAG; cost.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Retrieval-augmented generation (RAG)

RAG means: "Fetch the data that matters, add it to the prompt, let the LLM write." [Lecture 13 notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)

## How Lecture 13 derived it

- The question "When is Lecture 12?" went through a tool that reads the lectures sheet. [Lecture 13 notes, 01](../../raw/lectures/lecture-13-notes.md#01-name-the-three-steps)
- The room named each step: 1 Retrieval (the tool reads the sheet), 2 Augmentation (the server adds it to the prompt), 3 Generation (the LLM writes the answer). [Lecture 13 notes, 01](../../raw/lectures/lecture-13-notes.md#01-name-the-three-steps)
- "Nothing new was taught. You derived RAG from what you had already built." [Lecture 13 notes, 01](../../raw/lectures/lecture-13-notes.md#01-name-the-three-steps)
- Swap the sheet for Supabase and step 1 is still retrieval. [Lecture 13 notes, 01](../../raw/lectures/lecture-13-notes.md#01-name-the-three-steps)

## Tool call or RAG?

- A plain tool call already retrieves, augments and generates, so in principle it is RAG. [Lecture 13 notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)
- People usually mean that plus the tricks for when a plain fetch is not enough: chunks, labels, an index, SQL. [Lecture 13 notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)
- "If it fits and the bill is fine, a plain tool call is enough. If not, send the fewest tokens that still answer." [Lecture 13 notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)

## Common mistake

- Thinking the context window is the only reason to go past a plain tool call: most teams hit the budget first. [Lecture 13 notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)
- Thinking a bigger LLM removes the need for chunks: it moves the line, and you pay for every token you send. [Lecture 13 notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)

See also: [Lecture 13](../lectures/lecture-13.md), [Chunk](chunk.md), [Label](label.md), [Index](index.md)
