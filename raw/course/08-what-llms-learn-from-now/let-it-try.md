---
title: 8.2 Learning by trying · What do language models learn from now?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/08-what-llms-learn-from-now/let-it-try
file: c8/module-2/first-principles/08-what-llms-learn-from-now/let-it-try.html
about: Chapter 8 · checks Lesson 2 of 7 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 160
---

# Learning by trying

Give the model a hard maths problem and let it write out its working before the answer. Check only the last line. Ask the same problem sixteen times: the dice give sixteen different attempts. Every token in a winning attempt is nudged up, every token in a losing one down.

> Caption: Run rounds until there is nothing left to learn.

What you just found

Attempts that paused to check a step won more often, so pausing became a habit. **The model taught itself to double-check**, from nothing but right or wrong at the end.

Once every attempt passes, there is no difference left between winners and losers, so that problem has nothing more to teach. It is used up, like a worksheet you have already solved. So labs need a steady supply of fresh, hard, honest checks. And each problem now costs sixteen attempts of thousands of tokens each: that is where the computing went.
