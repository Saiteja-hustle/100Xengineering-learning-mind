---
title: Label
summary: Label: a tag saying where a chunk sits (module, week, lecture), so you can filter. Lecture 13: Verifier's Law and Amazon's 60,000 phones.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Label

A label is "A tag that says where a chunk sits (module, week, lecture), so you can filter." [Lecture 13 notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)

## How Lecture 13 derived it

- Sending every chunk costs one call per chunk, so mark every chunk with where it sits. [Lecture 13 notes, 06](../../raw/lectures/lecture-13-notes.md#06-label-the-chunks-then-filter)
- The first idea, lecture numbers, failed: Verifier's Law comes up in almost every lecture. The label needs what each part covers. [Lecture 13 notes, 06](../../raw/lectures/lecture-13-notes.md#06-label-the-chunks-then-filter)
- Give each module a list of its words. "Verifier's Law" is on Module 2's list, so send only Module 2's chunks. [Lecture 13 notes, 06](../../raw/lectures/lecture-13-notes.md#06-label-the-chunks-then-filter)
- Amazon does this: 60,000 phones, 2,000 delivered tomorrow by 3 pm, 23 Samsung, 7 in your budget. [Lecture 13 notes, 06](../../raw/lectures/lecture-13-notes.md#06-label-the-chunks-then-filter)
- "Label the chunks, then filter. Plenty of RAG in production is just this." [Lecture 13 notes, 06](../../raw/lectures/lecture-13-notes.md#06-label-the-chunks-then-filter)

## Not the keyword fix again

- With the keyword fix, the LLM had to guess the one word to search for. Here it picks one of three modules, and you wrote down what each covers. [Lecture 13 notes, 06](../../raw/lectures/lecture-13-notes.md#06-label-the-chunks-then-filter)
- Choosing labels needs domain knowledge. [Lecture 13 notes, 07](../../raw/lectures/lecture-13-notes.md#07-to-label-it-know-the-domain)

See also: [Index](index.md), [Domain knowledge](domain-knowledge.md), [Chunk](chunk.md), [Lecture 13](../lectures/lecture-13.md)
