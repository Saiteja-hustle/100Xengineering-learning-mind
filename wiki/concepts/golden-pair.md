---
title: Golden pair
summary: An ideal input plus the ideal output, written before the run; Lecture 10 used one to diagnose a hallucination. One golden dataset entry.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Golden pair

A golden pair is the ideal input and the ideal output for one task, written before you run the model. Together they are one golden dataset entry. [Lecture 10 notes, 06](../../raw/lectures/lecture-10-notes.md#06-diagnose-with-a-golden-pair)

## How Lecture 10 used it

- The ideal input was the breaking query, "Which track should I choose in 100x Engineers cohort?". [Lecture 10 notes, 01](../../raw/lectures/lecture-10-notes.md#01-the-test-query)
- The ideal output was the 7-out-of-10 answer with the untaught tools removed. [Lecture 10 notes, 06](../../raw/lectures/lecture-10-notes.md#06-diagnose-with-a-golden-pair)
- Run the input, put the actual output beside the ideal, and name what caused the difference. [Lecture 10 notes, 06](../../raw/lectures/lecture-10-notes.md#06-diagnose-with-a-golden-pair)
- Here the cause was in the course's own data: the curriculum says the No Code track uses UI builders but never names one. [Lecture 10 notes, 06](../../raw/lectures/lecture-10-notes.md#06-diagnose-with-a-golden-pair)
- Missing context is the most common cause. [Lecture 10 notes, 06](../../raw/lectures/lecture-10-notes.md#06-diagnose-with-a-golden-pair)

## What it is used for

- In the practice step, write the golden pair for one task before you run anything, then score the bare and with-context runs out of 10. [Lecture 10 notes, 14](../../raw/lectures/lecture-10-notes.md#14-practice)
- It is the reference answer an expert-work listing asks for. [Office hour, 02](../../raw/practice/lecture-10-office-hour.md#02-it-is-the-sheet-you-are-filling)
- Repeat it for one task, 100 or 200 times, and it becomes a golden dataset for that task. [Office hour, 02](../../raw/practice/lecture-10-office-hour.md#02-it-is-the-sheet-you-are-filling)

## Common mistake

- Writing it after the run. The sheet asks for the golden pair "written before the run". [Office hour, 02](../../raw/practice/lecture-10-office-hour.md#02-it-is-the-sheet-you-are-filling)

See also: [Golden dataset](golden-dataset.md), [Lecture 10](../lectures/lecture-10.md)
