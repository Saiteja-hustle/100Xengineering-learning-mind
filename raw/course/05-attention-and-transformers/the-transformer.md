---
title: 5.5 The transformer: many questions, many layers · What are attention and transformers?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/05-attention-and-transformers/the-transformer
file: c8/module-2/first-principles/05-attention-and-transformers/the-transformer.html
about: Chapter 5 · attention Lesson 5 of 7 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 116
---

# The transformer: many questions, many layers

- **Many questions.** One question per token is not enough, so the model asks many side by side. Each one is called a head. GPT-3 runs 96.
- **Order.** The map has no sense of order, so each token's spot also gets a position stamp: its place in line.
- **Stack it.** GPT-3 stacks 96 layers. Lower ones tend to sort out grammar, higher ones meaning.

That stack is a **transformer**, the T in GPT. Nobody wrote a rule that says "look at France". Looking at France lowered the loss.

> Principle 10Meaning comes from company. Every token listens to the ones before it, and becomes what it hears.
