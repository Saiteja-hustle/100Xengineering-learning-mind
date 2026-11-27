---
title: Lecture 13: Retrieval-augmented generation
summary: Lecture 13 (Fri 20 Nov 2026, both tracks): RAG as retrieve, augment, generate; 2,834-token sheet, 128,000-token window, chunks, labels, index, Retrieval Bench.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 13: Retrieval-augmented generation

Lecture 13, "Retrieval-augmented generation", Fri 20 Nov 2026, "combined theory", Arc 3: Context. [Code sheet](../../raw/sheet/code-track.md#fri-20-nov-2026--13-retrieval-augmented-generation)

- Both tracks; the no-code sheet has the same row. [No-code sheet](../../raw/sheet/no-code-track.md#fri-20-nov-2026--13-retrieval-augmented-generation)
- The sheet's Status still says "Planned". [Code sheet](../../raw/sheet/code-track.md#fri-20-nov-2026--13-retrieval-augmented-generation)
- It was taught: the notes are dated "20 November 2026 · Both tracks". [Notes](../../raw/lectures/lecture-13-notes.md)
- The question: how do you send the LLM only the few chunks that matter? [Overview](../../raw/lectures/lecture-13-overview.md)

## What happened, in order

- 01: "When is Lecture 12?" The room named the three steps: retrieval, augmentation, generation. Together, RAG. [Notes, 01](../../raw/lectures/lecture-13-notes.md#01-name-the-three-steps)
- 01: MCP solves a scaling problem: 100 tools and 10 LLMs means 1,000 connections. [Notes, 01](../../raw/lectures/lecture-13-notes.md#01-name-the-three-steps)
- 02: "Which lecture teaches Verifier's Law?" has no number, so no tool call; the LLM made up "Lecture 12: Security and cryptography." [Notes, 02](../../raw/lectures/lecture-13-notes.md#02-break-it-a-question-with-no-number)
- 03: Three fixes: check for a number, LLM picks the keyword, paste the whole sheet. Only pasting can work; it still said Lecture 12, since the sheet has only dates and titles. [Notes, 03](../../raw/lectures/lecture-13-notes.md#03-three-fixes-from-the-chat)
- 04: Pasting everything crossed the context window and the API answered 400. A bigger LLM only moves the line. [Notes, 04](../../raw/lectures/lecture-13-notes.md#04-paste-it-all-until-it-does-not-fit)
- 05: Chunking works, but every question pays for every chunk. [Notes, 05](../../raw/lectures/lecture-13-notes.md#05-cut-it-into-chunks)
- 06: Label chunks by module, then filter: "Verifier's Law" is on Module 2's list. The labels make an index. [Notes, 06](../../raw/lectures/lecture-13-notes.md#06-label-the-chunks-then-filter)
- 07: Labelling needs domain knowledge. With structured data, the LLM writes SQL from the schema; the server runs it on Supabase. [Notes, 07](../../raw/lectures/lecture-13-notes.md#07-to-label-it-know-the-domain)
- 08: A plain tool call is RAG in principle; most teams hit the budget first. [Notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)
- 09: Do all seven stations of the Retrieval Bench. [Notes, 09](../../raw/lectures/lecture-13-notes.md#09-now-do-the-retrieval-bench)

## Numbers to remember

- The tool takes a lecture number, 1 to 19. [Notes, 02](../../raw/lectures/lecture-13-notes.md#02-break-it-a-question-with-no-number)
- The lectures sheet is 2,834 tokens. [Notes, 04](../../raw/lectures/lecture-13-notes.md#04-paste-it-all-until-it-does-not-fit)
- GPT-OSS 120B on Groq reads about 128,000 tokens; a chat guess was 1 million. [Notes, 04](../../raw/lectures/lecture-13-notes.md#04-paste-it-all-until-it-does-not-fit)
- Five or six pastes crossed the line. The largest LLMs read 1 to 2 million tokens. [Notes, 04](../../raw/lectures/lecture-13-notes.md#04-paste-it-all-until-it-does-not-fit)
- A million tokens in chunks of 100,000 is 10 chunks, 10 calls; 1,000 chunks, 1,000 calls. [Notes, 05](../../raw/lectures/lecture-13-notes.md#05-cut-it-into-chunks)
- Amazon phones: 60,000, then 2,000, 23 Samsung, 7 in budget. [Notes, 06](../../raw/lectures/lecture-13-notes.md#06-label-the-chunks-then-filter)
- One Retrieval Bench question used 424 tokens. [Notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)
- A bill can grow from $100 to a million dollars; the same questions can cost $100 or $10,000. [Notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)

## Words it introduced

- RAG: "Fetch the data that matters, add it to the prompt, let the LLM write." [Notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)
- Context window: "The most tokens an LLM reads at once." [Notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)
- Chunk: "A piece of the data small enough to fit." [Notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)
- Label: "A tag that says where a chunk sits (module, week, lecture), so you can filter." [Notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)
- Index: "The labels read like a contents page: go straight to the right chunk." [Notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)
- Domain knowledge: "Knowing the things in your data well enough to label them." [Notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)

## After the lecture

- Run the Retrieval Bench with a Groq key (from the Tool Bench, or console.groq.com/keys). [Notes, 09](../../raw/lectures/lecture-13-notes.md#09-now-do-the-retrieval-bench)
- No practice set or due date is written. [Overview](../../raw/lectures/lecture-13-overview.md)

## Pages

- Overview, the lecture in one line plus the bench: https://100x-curriculum.vercel.app/c8/module-2/lecture-13-retrieval-augmented-generation/ [Overview](../../raw/lectures/lecture-13-overview.md)
- Notes, with sketches and "Check yourself": https://100x-curriculum.vercel.app/c8/module-2/lecture-13-retrieval-augmented-generation/notes [Notes](../../raw/lectures/lecture-13-notes.md)

See also: [Retrieval-augmented generation](../concepts/retrieval-augmented-generation.md), [Chunk](../concepts/chunk.md), [Label](../concepts/label.md), [Index](../concepts/index.md), [Domain knowledge](../concepts/domain-knowledge.md)
