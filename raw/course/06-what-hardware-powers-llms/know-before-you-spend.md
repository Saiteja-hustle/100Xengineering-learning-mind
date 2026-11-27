---
title: 6.5 Scaling laws: know before you spend · What hardware runs a language model?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/06-what-hardware-powers-llms/know-before-you-spend
file: c8/module-2/first-principles/06-what-hardware-powers-llms/know-before-you-spend.html
about: Chapter 6 · chips Lesson 5 of 6 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 113
---

# Scaling laws: know before you spend

Answering is the cheap part. Training is the big bill: for every token it reads, training costs about 6 steps per dial, three times the cost of answering. Meta trained its largest Llama 3 model, with about 400 billion dials, on 15 trillion tokens, using 16,000 GPUs for months. That costs tens to hundreds of millions of dollars. You do not get to try twice.

> Caption: Guess the big model's loss. Then extend the line.

What you just found

Engineers call these lines **scaling laws**. The line also says how to spend: grow the dials and the reading together, about twenty tokens for every dial.
