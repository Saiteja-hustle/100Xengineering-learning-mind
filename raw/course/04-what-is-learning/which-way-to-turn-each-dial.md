---
title: 4.8 Loss and gradient: which way to turn each dial · What is learning?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/04-what-is-learning/which-way-to-turn-each-dial
file: c8/module-2/first-principles/04-what-is-learning/which-way-to-turn-each-dial.html
about: Chapter 4 · learning Lesson 8 of 11 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 140
---

# Loss and gradient: which way to turn each dial

A new model starts with random dials. Cover the last token of a real sentence, let it guess, then uncover. It gave Paris a 2% chance. The score for how far off it was is the **loss**. Lower is better. Picture the loss as hills and valleys, with you standing on them in fog.

> Caption: Reach the bottom in 8 steps or fewer.

What you just found

The slope under your feet is the **gradient**. Some maths works backwards from the mistake and tells every dial which way to turn, all at once. Walking downhill this way is **gradient descent**.

In a real model every step is small, because the same dials serve every sentence. Turn one hard to make "Paris" certain and a thousand other sentences get worse.
