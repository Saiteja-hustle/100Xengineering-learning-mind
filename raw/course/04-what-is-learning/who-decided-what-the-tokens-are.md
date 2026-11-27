---
title: 4.3 Tokens: who decided them? · What is learning?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/04-what-is-learning/who-decided-what-the-tokens-are
file: c8/module-2/first-principles/04-what-is-learning/who-decided-what-the-tokens-are.html
about: Chapter 4 · learning Lesson 3 of 11 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 140
---

# Tokens: who decided them?

Start with 256 tokens, one for each possible byte. In English that is about one per letter. It works, but then " the capital of France is" is 25 tokens, and the model must guess 25 times to write it. Bigger tokens mean fewer guesses. Nobody picks them by hand. The machine counts.

> Caption: Merge pairs until "the" is one token.

What you just found

That is **byte pair encoding**. About fifty thousand merges later, those 25 bytes are 5 tokens. Common words become one token. Rare words stay in pieces: `un | believ | able` is three tokens. A word nobody has written yet can still be spelled byte by byte, so no text is ever unknown.

A byte is a pattern we agreed on. A token is a pattern a machine counted.
