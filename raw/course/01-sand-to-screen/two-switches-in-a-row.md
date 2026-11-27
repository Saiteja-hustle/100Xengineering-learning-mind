---
title: 1.3 The carry: two switches in a row · How does sand do maths?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/01-sand-to-screen/two-switches-in-a-row
file: c8/module-2/first-principles/01-sand-to-screen/two-switches-in-a-row.html
about: Chapter 1 · sand to bits Lesson 3 of 7 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 130
---

# The carry: two switches in a row

Now wire two switches one after the other on the same wire.

> Caption: Try all four combinations.

What you just found

Current gets through only when both are on. Now look at what adding two binary digits needs:

| A + B | In binary | Carry digit |
| --- | --- | --- |
| 0 + 0 | 00 | 0 |
| 0 + 1 | 01 | 0 |
| 1 + 0 | 01 | 0 |
| 1 + 1 | 10 | 1 |

The carry is 1 only when both are 1: exactly the circuit you just tested. One more small circuit gives the other digit, and together they make an **adder**.
