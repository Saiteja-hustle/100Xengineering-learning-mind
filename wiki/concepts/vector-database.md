---
title: Vector database
summary: Lecture 14: a database built to find the closest embeddings among millions; 183 passages fit a 281 KB file, 100 million need about 154 GB.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Vector database

A vector database is "A database built to find the closest embeddings among millions, fast." Lecture 14. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

## How Lecture 14 got there

- Asked at Cohere: "Do you need a vector database?" The better answer: it depends, and you cannot say until you know the data and its golden set. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)
- First decision: do you need embeddings at all? Keyword search found 5 of 10; if users type the exact words, that may be enough. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)
- Second decision: where do the numbers live? 183 passages, each 384 numbers at 4 bytes a number, is about 281 KB. A plain file holds that. That is what the lab does. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

## When you need one

- At 100 million passages the numbers come to about 154 GB, and you need a database that finds the closest without reading every row. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)
- Start with the Postgres you already have: its pgvector add-on stores and searches these numbers, and Supabase includes it. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)
- Move to a dedicated vector database only when a real limit says so: a file too big, a search too slow. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

## Common mistake

- Mixing up the numbers and their store: "The embedding is the numbers. A vector database is only where you keep them." [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

See also: [Embedding](embedding.md), [Golden set](golden-set.md), [Lecture 14](../lectures/lecture-14.md)
