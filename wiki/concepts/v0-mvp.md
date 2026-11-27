---
title: V0 / MVP
summary: The V0 or MVP is the cheapest build that can test the hypothesis, and nothing more. Lecture 3: search, form or chat, picked by replay.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# V0 / MVP

The V0, or MVP, is the cheapest build that can test the hypothesis, and nothing more. Lecture 3 named it. [Lecture 3 notes, 15](../../raw/lectures/lecture-03-notes.md#15-what-to-do-next)

## How Lecture 3 got there

- The room voted search box 17, chat 13, form 3. [Lecture 3 notes, 09](../../raw/lectures/lecture-03-notes.md#09-the-vote-that-lost)
- Replaying the golden output, Aarav asked "What does backtesting mean?" A search box has no memory and no context, so chat won. [Lecture 3 notes, 09](../../raw/lectures/lecture-03-notes.md#09-the-vote-that-lost)
- Rule of thumb: about 90% of first problems fit one of three. One query, one answer: search. Many inputs: form. Follow-ups that need memory: chat. [Lecture 3 notes, 09](../../raw/lectures/lecture-03-notes.md#09-the-vote-that-lost)

## What it is for

- Build the cheapest one first and add nothing until it is verified. [Lecture 3 notes, 09](../../raw/lectures/lecture-03-notes.md#09-the-vote-that-lost)
- In Gradio the chat starts as an echo: `gr.ChatInterface(fn=respond)`. [Lecture 3 notes, 12](../../raw/lectures/lecture-03-notes.md#12-four-lines-that-are-the-whiteboard)

## Common mistakes

- Picking the interface before the replay: pick it after you replay the user's conversation with your ideal output, never before. [Lecture 3 notes, 09](../../raw/lectures/lecture-03-notes.md#09-the-vote-that-lost)

See also: [Manual MVP](manual-mvp.md), [Spec](spec.md), [Lecture 3](../lectures/lecture-03.md)
