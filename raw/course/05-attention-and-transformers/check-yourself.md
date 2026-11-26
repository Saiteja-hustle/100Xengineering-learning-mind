---
title: 5.7 Check yourself · What are attention and transformers?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/05-attention-and-transformers/check-yourself
file: c8/module-2/first-principles/05-attention-and-transformers/check-yourself.html
about: Chapter 5 · attention Lesson 7 of 7 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 305
---

# Check yourself

Answer each one in your head, then open it.

**What is the difference between a token's number and its embedding?**

The number is a label that says nothing about meaning. The embedding is a list of numbers found by training.

**Why do "Paris" and "London" drift together if nobody rates the words?**

When they sit close, one sentence teaches both, which lowers the loss. Lower loss is the only direction nudges push.

**What problem does "bank" expose, and what solves it?**

A token gets its spot alone, before seeing its neighbours. Attention lets it move based on the words around it.

**Why can a token not look at the tokens after it?**

They are the answer it is being trained to guess.

**Why does doubling a text roughly quadruple the listening?**

Every token listens to every earlier one, so the work grows with the number of pairs.

**Words you now own**

- **Embedding**: A token's list of numbers: its spot on the map of meaning.
- **Vector**: A list of numbers.
- **Attention**: Each token matches its question against earlier tokens' labels and blends their messages.
- **Query, key, value**: Question, label, message.
- **Head**: One of many questions asked side by side.
- **Layer**: One round of listen, then think.
- **Transformer**: A stack of such layers.

## In your build

- The model can only listen to what is in the prompt. In [Lecture 10](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s02) the same question scored 1, then 5, then 7 as more of the real curriculum went in. If a fact is not in the context window, nothing can pay attention to it.
- Double the prompt and the listening work roughly quadruples. Cut what the model does not need.
- Embeddings are what search by meaning runs on. You will use them in Lecture 13.
