---
title: 5.1 Embeddings: a map of words · What are attention and transformers?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/05-attention-and-transformers/
file: c8/module-2/first-principles/05-attention-and-transformers/index.html
about: Chapter 5 · attention Lesson 1 of 7 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 155
---

# Embeddings: a map of words

**Why this matters:** A model can only use what is in your prompt. This chapter shows why, and why long prompts cost more.

A token's number is only a label. 4881 for France says nothing about 6342 for Paris. So rate every token on a few scales instead, like "how French" and "how much a city". With two scales, every token is a spot on a map.

> Caption: Mark where Berlin belongs. Then find it with arithmetic.

What you just found

- Nobody writes the ratings. Each one is a dial. If Paris and London sit close, one sentence ("flew to Paris") teaches both, and the loss drops. **The mistakes drew the map.**
- A real map has thousands of scales: GPT-3, an OpenAI model from 2020, used about twelve thousand. So keep it as a list of numbers, called a **vector**. A token's list is its **embedding**.
