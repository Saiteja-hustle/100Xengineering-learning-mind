---
title: 7.3 RLHF: when nobody can write the answer · How does a guesser become an assistant?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/07-guesser-to-assistant/when-nobody-can-write-the-answer
file: c8/module-2/first-principles/07-guesser-to-assistant/when-nobody-can-write-the-answer.html
about: Chapter 7 · assistant Lesson 3 of 7 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 95
---

# RLHF: when nobody can write the answer

A fine-tuned model answers anything it is asked. We also want it helpful, honest and safe, and nobody can write that down as an answer key. But people can pick the better of two answers.

> Caption: Pick the better answer, four times.

What you just found

A second, smaller model learns to predict which answer people pick. That is the **judge**. The big model writes an answer, the judge scores it, and the score is the feedback. This is **reinforcement learning from human feedback**, or **RLHF**.
