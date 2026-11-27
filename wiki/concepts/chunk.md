---
title: Chunk
summary: Chunk: a piece of the data small enough to fit the context window. Lecture 13: 10 chunks of 100,000 tokens, and the cost of sending all.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Chunk

A chunk is "A piece of the data small enough to fit." Cutting the data this way is chunking. [Lecture 13 notes, 05](../../raw/lectures/lecture-13-notes.md#05-cut-it-into-chunks)

## How Lecture 13 derived it

- Pasting everything crossed GPT-OSS 120B's context window of about 128,000 tokens, and the API answered 400. [Lecture 13 notes, 04](../../raw/lectures/lecture-13-notes.md#04-paste-it-all-until-it-does-not-fit)
- The rule: keep the same LLM, and call it as many times as you like. [Lecture 13 notes, 04](../../raw/lectures/lecture-13-notes.md#04-paste-it-all-until-it-does-not-fit)
- So cut the data into pieces that fit: a million tokens in chunks of 100,000 is 10 chunks. [Lecture 13 notes, 05](../../raw/lectures/lecture-13-notes.md#05-cut-it-into-chunks)
- Send each chunk with the question, one call at a time, until a chunk holds the answer. [Lecture 13 notes, 05](../../raw/lectures/lecture-13-notes.md#05-cut-it-into-chunks)

## The catch

- One question now costs 10 calls; with 1,000 chunks, 1,000 calls. Slow, and you pay for every one. [Lecture 13 notes, 05](../../raw/lectures/lecture-13-notes.md#05-cut-it-into-chunks)
- The fix is to label the chunks and send only the ones that matter. [Lecture 13 notes, 06](../../raw/lectures/lecture-13-notes.md#06-label-the-chunks-then-filter)

See also: [Label](label.md), [Retrieval-augmented generation](retrieval-augmented-generation.md), [Lecture 13](../lectures/lecture-13.md)
