---
title: Golden set
summary: Lecture 14: questions where you already know which passage holds the answer; score every search change on it with recall at 3.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Golden set

A golden set is "Golden pairs: questions where you already know which passage holds the answer." Lecture 14. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

## How Lecture 14 got there

- The lecture had ten questions, A to J, and for each one it knew which passage holds the answer. [Lecture 14 notes, 01](../../raw/lectures/lecture-14-notes.md#01-the-pile-and-the-ten-questions)
- Those ten are the golden set: ten golden pairs, the idea from Lecture 10. [Lecture 14 notes, 03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)
- Rule from the lecture: "Know the right answers first. Then count how often your search finds them." [Lecture 14 notes, 03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)

## Recall at 3: the score you count on it

- Recall at 3 is "How often the right passage lands in the top 3, over the golden set." [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)
- Counting shared words scored 5 of 10, or 50%. [Lecture 14 notes, 03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)
- Then rare words 6 of 10, then meaning 8 of 10. [Lecture 14 notes, 07](../../raw/lectures/lecture-14-notes.md#07-score-by-meaning)

## What it is used for

- Score every change to your search. [Lecture 14 overview](../../raw/lectures/lecture-14-overview.md)
- Choose an embedding model: Claude cannot tell you which one fits your data. "Your golden set can." [Lecture 14 notes, 06](../../raw/lectures/lecture-14-notes.md#06-pick-the-smallest-model-that-works)
- Decide if you need a vector database: you cannot say until you know the data and its golden set. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)
- Interview answer for "How do you know your retrieval works?": name the set and the number. [Lecture 14 notes, 03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)

## Common mistake

- Choosing how to search before you know the data. On data you do not know, "The golden set comes first." [Lecture 14 notes, 04](../../raw/lectures/lecture-14-notes.md#04-make-rare-words-count-more)

See also: [Golden dataset](golden-dataset.md), [BM25](bm25.md), [Embedding](embedding.md), [Lecture 14](../lectures/lecture-14.md)
