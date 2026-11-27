---
title: 5.3 Attention: every token asks a question · What are attention and transformers?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/05-attention-and-transformers/every-token-asks-a-question
file: c8/module-2/first-principles/05-attention-and-transformers/every-token-asks-a-question.html
about: Chapter 5 · attention Lesson 3 of 7 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 182
---

# Attention: every token asks a question

Every token makes three things from its list of numbers: a **question** (what it is looking for), a **label** (what it offers) and a **message** (what it passes on if chosen). Follow the last token, "is".

> Caption: Pick the two words "is" should listen to most.

What you just found

1. **Ask.** "is" asks: what am I describing? Every earlier token holds up its label.
2. **Match.** Score how well the question fits each label. A better fit gets a higher score.
3. **Share.** Turn the scores into shares that add up to 100.
4. **Collect.** Take in each token's message at its share, and move to a new spot.

It is no longer just "is". It is "is, after the capital of France". That is **attention**. Engineers call the three things query, key and value. This key is only a label: not your API key from Lecture 4, and not a row's key from chapter 2. Each token reads only the tokens before it, and every token does this at the same time.
