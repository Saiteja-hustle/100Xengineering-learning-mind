---
title: Golden dataset
summary: Your ideal input-output pairs, written by hand. Lecture 1: 1 plus 2 gives 3; task is three golden pairs plus one rejected.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Golden dataset

"Your ideal input-output pairs, written down. Test set for a rule; unit tests for the code." Lecture 1. [Lecture 1 notes, 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)

## How Lecture 1 got there

- Round one of the verify game: an app that adds two numbers, no calculator allowed. [Lecture 1 notes, 09](../../raw/lectures/lecture-01-notes.md#09-the-verify-game-round-one-an-app-that-adds-two-numbers)
- Know the process, define the input (two numbers) and the output (the sum), then write ideal pairs: 1 plus 2 gives 3, 3 plus 2 gives 5. [Lecture 1 notes, 09](../../raw/lectures/lecture-01-notes.md#09-the-verify-game-round-one-an-app-that-adds-two-numbers)
- "Every ML engineer at the labs has built one." [Lecture 1 notes, 09](../../raw/lectures/lecture-01-notes.md#09-the-verify-game-round-one-an-app-that-adds-two-numbers)

## What it is used for

- When an LLM writes Python from your rule in English, your golden pairs become the unit tests that check the code. [Lecture 1 notes, 13](../../raw/lectures/lecture-01-notes.md#13-from-the-qa)
- Lecture 10 used one golden pair (ideal input, ideal output) to name why an answer went wrong; repeat it for one task, 100 or 200 times, and it becomes a golden dataset for that task. [Lecture 10 office hour, 02](../../raw/practice/lecture-10-office-hour.md#02-it-is-the-sheet-you-are-filling)

## The Lecture 1 task

- Write three golden pairs by hand: three inputs with outputs you would accept, plus one you would reject and why. "No LLM in this step." [Lecture 1 notes, 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)

See also: [Golden pair](golden-pair.md), [Verifier](verifier.md), [Input, process, output](input-process-output.md), [Lecture 1](../lectures/lecture-01.md)
