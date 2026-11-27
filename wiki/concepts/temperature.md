---
title: Temperature
summary: Controls randomness in the model's output. Lecture 10: at 0 it still hallucinated; lowering it doesn't supply missing context.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Temperature

Temperature "Controls randomness in the output. Lowering it doesn't supply missing context." Lecture 10. [Lecture 10 notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)

## How Lecture 10 got there

- It was tried as one of two fixes for hallucination, next to a better prompt. [Lecture 10 notes, 05](../../raw/lectures/lecture-10-notes.md#05-two-fixes-that-dont-work-alone)
- At 0 with the full-context prompt, the model still hallucinated: a deterministic wrong answer is still wrong. [Lecture 10 notes, 05](../../raw/lectures/lecture-10-notes.md#05-two-fixes-that-dont-work-alone)
- Low temperature plus a system prompt is untested; the lecture asks you to run it and report back. [Lecture 10 notes, 05](../../raw/lectures/lecture-10-notes.md#05-two-fixes-that-dont-work-alone)

## Common mistake

- Treating it as a cure. "Any fix you hear is a hypothesis until your own test says otherwise." [Lecture 10 notes, 05](../../raw/lectures/lecture-10-notes.md#05-two-fixes-that-dont-work-alone)

See also: [Context](context.md), [Lecture 10](../lectures/lecture-10.md)
