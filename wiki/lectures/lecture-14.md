---
title: Lecture 14: Building RAG apps
summary: Lecture 14 (Sat 21 Nov 2026, code track): token budget, golden set of ten, shared words 5, rare words 6, meaning 8 of 10; RAG Lab levels 5 to 9.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 14: Building RAG apps

Lecture 14, "Building RAG apps", Sat 21 Nov 2026: a separate practical, one session per track. [Sheet](../../raw/sheet/code-track.md#sat-21-nov-2026--14-building-rag-apps)

- The no-code row asks learners to "Build a RAG flow over their own documents and show one answer that cites its source chunk." [Sheet](../../raw/sheet/no-code-track.md#sat-21-nov-2026--14-building-rag-apps)
- The question: which few passages do you send, and how do you know your search finds them? Code track: you write Lecture 13's retrieve step in Python, in the RAG Lab. [Notes](../../raw/lectures/lecture-14-notes.md)
- In one line: "The token budget, not the window, decides how much you send." [Overview](../../raw/lectures/lecture-14-overview.md)

## What happened, in order

- 01: Our notes, Lectures 1 to 12, cut by paragraph; GPT-OSS 120B on Groq; ten questions, A to J, with known answer passages. [Notes-01](../../raw/lectures/lecture-14-notes.md#01-the-pile-and-the-ten-questions)
- 02: Pasting all 183 passages: Groq refuses. They fit the window, not the free key. [Notes-02](../../raw/lectures/lecture-14-notes.md#02-paste-all-183-and-count)
- 03: Score by how many different words a passage shares with the question; keep the top 3. [Notes-03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)
- 04: Weight each shared word by how rare it is, log(N / seen_in(w)): the core of BM25. [Notes-04](../../raw/lectures/lecture-14-notes.md#04-make-rare-words-count-more)
- 05: Like houses plotted by size and price, texts get numbers so alike meanings land close. [Notes-05](../../raw/lectures/lecture-14-notes.md#05-teach-a-machine-what-words-mean)
- 06: Smallest embedding model that finds what keywords missed: gte-small. [Notes-06](../../raw/lectures/lecture-14-notes.md#06-pick-the-smallest-model-that-works)
- 07: Multiply two embeddings pair by pair and add up: cosine similarity. [Notes-07](../../raw/lectures/lecture-14-notes.md#07-score-by-meaning)
- 08: Vector database? It depends on the data and golden set; here a plain file is enough. [Notes-08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

## Scores on the ten questions, in order

- Shared words: 5 of 10, found A, E, F, G and I. Missed B, J. [Notes-03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)
- Rare words (BM25): 6 of 10, found A, E, F, G, I and J. J rose from place 41; B stayed at 27. [Notes-04](../../raw/lectures/lecture-14-notes.md#04-make-rare-words-count-more), [Notes-07](../../raw/lectures/lecture-14-notes.md#07-score-by-meaning)
- Meaning (gte-small): 8 of 10, found A, B, C, D, E, G, H and I. F fell to place 10, J to place 6. [Notes-07](../../raw/lectures/lecture-14-notes.md#07-score-by-meaning)
- Level 5 joins both ranked lists: guess 9, 10 or 8, then run it. [Notes-09](../../raw/lectures/lecture-14-notes.md#09-finish-levels-5-to-9)

## Numbers to remember

- 183 passages; Lecture 1 alone is 16 of them. [Notes-01](../../raw/lectures/lecture-14-notes.md#01-the-pile-and-the-ten-questions)
- 28,801 tokens of notes; a window of about 128,000; a free Groq key takes 8,000 tokens a minute. [Notes-02](../../raw/lectures/lecture-14-notes.md#02-paste-all-183-and-count)
- Recall at 3 for shared words: 5 of 10, or 50%. [Notes-03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)
- The word lecture is in 47 passages, weight about 1.4; law is in 2, weight about 4.5. [Notes-04](../../raw/lectures/lecture-14-notes.md#04-make-rare-words-count-more)
- gte-small: 33 million parameters, about 70 MB, 384 numbers per passage. GPT-OSS 120B: 120 billion. [Notes-06](../../raw/lectures/lecture-14-notes.md#06-pick-the-smallest-model-that-works)
- B's top passage had closeness 0.869. [Notes-06](../../raw/lectures/lecture-14-notes.md#06-pick-the-smallest-model-that-works)
- 183 passages of 384 numbers at 4 bytes: about 281 KB. 100 million passages: about 154 GB. [Notes-08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

## Words it introduced

- Top-k: "How many passages you keep and send. Here k is 3." [Notes-08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)
- Embedding model: "The program that turns text into an embedding." [Notes-08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)
- Token budget, golden set (with recall at 3), BM25, embedding (with cosine similarity), vector database: pages below. [Notes-08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

## After the lecture

- Finish RAG Lab levels 5 to 9 "before the office hour on Tuesday 24 November". Levels 1 to 4 were live. [Overview](../../raw/lectures/lecture-14-overview.md#try-it-yourself)
- Each level adds one function to rag.py; download it and run it with your own Groq key. [Notes-09](../../raw/lectures/lecture-14-notes.md#09-finish-levels-5-to-9)

## Pages

- Overview, with lab link: https://100x-curriculum.vercel.app/c8/module-2/lecture-14-building-rag-apps/ [Overview](../../raw/lectures/lecture-14-overview.md)
- Notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-14-building-rag-apps/notes [Notes](../../raw/lectures/lecture-14-notes.md)
- No-code notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-14-building-rag-apps/notes-no-code [raw](../../raw/lectures/lecture-14-notes-no-code.md#from-one-right-answer-to-a-dependable-app)
- Office hour, Tue 24 Nov 2026: https://100x-curriculum.vercel.app/c8/module-2/lecture-14-building-rag-apps/office-hour [source](../../raw/practice/lecture-14-office-hour.md)

See also: [No-code track](lecture-14-no-code.md), [Golden set](../concepts/golden-set.md), [Token budget](../concepts/token-budget.md), [BM25](../concepts/bm25.md), [Embedding](../concepts/embedding.md), [Vector database](../concepts/vector-database.md), [Golden dataset](../concepts/golden-dataset.md)
