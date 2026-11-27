---
title: Token budget
summary: Lecture 14: the most tokens one question may send; 28,801 tokens of notes fit the window but not a free Groq key's 8,000 a minute.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Token budget

The token budget is "The most tokens one question may send." Lecture 14. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

## How Lecture 14 got there

- The guess: paste all 183 passages of the notes with one question. What comes back? Groq turns the request down. [Lecture 14 notes, 02](../../raw/lectures/lecture-14-notes.md#02-paste-all-183-and-count)
- Count the tokens with a for loop: the notes come to 28,801 tokens. [Lecture 14 notes, 02](../../raw/lectures/lecture-14-notes.md#02-paste-all-183-and-count)
- The context window of GPT-OSS 120B is about 128,000 tokens, so they fit. "The window is not what stopped it." [Lecture 14 notes, 02](../../raw/lectures/lecture-14-notes.md#02-paste-all-183-and-count)
- A free Groq key takes 8,000 tokens a minute, and one question with all 183 passages asks for 28,801. [Lecture 14 notes, 02](../../raw/lectures/lecture-14-notes.md#02-paste-all-183-and-count)

## What it is used for

- It decides how much you send: "You do not reach for RAG only when the window is full. The budget decides." [Lecture 14 notes, 02](../../raw/lectures/lecture-14-notes.md#02-paste-all-183-and-count)
- A paid key raises it, but every question still pays for every token you send. [Lecture 14 notes, 02](../../raw/lectures/lecture-14-notes.md#02-paste-all-183-and-count)
- You pick top-k, how many passages you keep, to fit your budget. [Lecture 14 notes, 03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)

## Common mistake

- Asked at Cursor and Moonshot AI why build RAG when windows hold a million tokens, most answers said cost and speed. Better: say what you hit, the 28,801 tokens against 8,000 a minute. [Lecture 14 notes, 02](../../raw/lectures/lecture-14-notes.md#02-paste-all-183-and-count)

See also: [Rate limit](rate-limit.md), [Golden set](golden-set.md), [Lecture 14](../lectures/lecture-14.md)
