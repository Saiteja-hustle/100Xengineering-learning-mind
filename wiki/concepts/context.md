---
title: Context
summary: The data that reaches the model inside its context window. Lecture 10: more context raised the score from 1 to 5 to 7, never 10.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Context

Context is "The data that reaches the model inside its context window." Lecture 10 named it; the word carries through every lecture from there. [Lecture 10 notes, 04](../../raw/lectures/lecture-10-notes.md#04-trained-never-to-say-no)

## How Lecture 10 got there

- The same question, same model, with only the context changed: none scored 1, a short block on the real tracks scored 5, the full C8 curriculum as CSV text scored 7. [Lecture 10 notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)
- At 7 it still named Zapier, which appears nowhere in the CSV. [Lecture 10 notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)
- "Hallucination = missing context + a trained habit of never saying no." [Lecture 10 notes, 04](../../raw/lectures/lecture-10-notes.md#04-trained-never-to-say-no)

## What it is used for

- Missing context is the most common cause of a wrong answer; a golden pair shows it. [Lecture 10 notes, 06](../../raw/lectures/lecture-10-notes.md#06-diagnose-with-a-golden-pair)
- A bridge to a trusted data source fixes the context half; that bridge is function calling. [Lecture 10 notes, 14](../../raw/lectures/lecture-10-notes.md#14-practice)

## Common mistakes

- Expecting more data to cure it: "Supplying data to a system that predicts reduces hallucination. It doesn't remove it." [Lecture 10 notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)
- Pasting a sheet as a table: it reached the model as an image; it had to be plain text first. [Lecture 10 notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)

See also: [Hallucination](hallucination.md), [Golden pair](golden-pair.md), [Function calling](function-calling.md), [Lecture 10](../lectures/lecture-10.md)
