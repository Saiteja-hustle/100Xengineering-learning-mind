---
title: Embedding
summary: Lecture 14: a list of numbers placing a text so like meanings land close; gte-small makes 384, cosine similarity scores closeness, 8 of 10 found.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Embedding

An embedding is "A list of numbers that places a text, so texts that mean the same land close." The program that makes it is an embedding model. Lecture 14. [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

## How Lecture 14 got there

- Keyword search could not find B, C, D and H: they share no rare word with their answer. [Lecture 14 notes, 04](../../raw/lectures/lecture-14-notes.md#04-make-rare-words-count-more)
- The whiteboard started with houses plotted by size and price: houses that are alike land close together. [Lecture 14 notes, 05](../../raw/lectures/lecture-14-notes.md#05-teach-a-machine-what-words-mean)
- Do the same with text: "Making things up" lands near "hallucination", with no word in common. The machine uses hundreds of numbers and picks what each measures. [Lecture 14 notes, 05](../../raw/lectures/lecture-14-notes.md#05-teach-a-machine-what-words-mean)

## Choosing the embedding model

- Pick the smallest model that works: start small, run the questions keyword search missed, and go up a size only if it fails. [Lecture 14 notes, 06](../../raw/lectures/lecture-14-notes.md#06-pick-the-smallest-model-that-works)
- The lecture used gte-small: 33 million parameters, about 70 MB, 384 numbers per passage. [Lecture 14 notes, 06](../../raw/lectures/lecture-14-notes.md#06-pick-the-smallest-model-that-works)
- gte-small downloads once and runs on your own machine. Your text never leaves it. [Lecture 14 notes, 06](../../raw/lectures/lecture-14-notes.md#06-pick-the-smallest-model-that-works)

## Cosine similarity: scoring closeness

- Multiply two lists of 384 numbers pair by pair and add up the products. The bigger the total, the closer the meanings. [Lecture 14 notes, 07](../../raw/lectures/lecture-14-notes.md#07-score-by-meaning)
- gte-small scales every list to size 1 (normalize_embeddings=True); for such lists this sum is the cosine similarity. [Lecture 14 notes, 07](../../raw/lectures/lecture-14-notes.md#07-score-by-meaning)
- Straight-line distance gives the same order here. "Cosine is the common default, not a law". [Lecture 14 notes, 07](../../raw/lectures/lecture-14-notes.md#07-score-by-meaning)

## What it found

- 8 of 10: A, B, C, D, E, G, H and I. But F fell to place 10 and J to place 6, both found by rare words. [Lecture 14 notes, 07](../../raw/lectures/lecture-14-notes.md#07-score-by-meaning)
- "Words find the exact term. Meaning finds other words for the same idea. Neither finds everything." [Lecture 14 notes, 07](../../raw/lectures/lecture-14-notes.md#07-score-by-meaning)

See also: [BM25](bm25.md), [Vector database](vector-database.md), [Golden set](golden-set.md), [Lecture 14](../lectures/lecture-14.md)
