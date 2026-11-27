---
title: 6.2 What does the chip wait for? · What hardware runs a language model?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/06-what-hardware-powers-llms/what-does-the-chip-wait-for
file: c8/module-2/first-principles/06-what-hardware-powers-llms/what-does-the-chip-wait-for.html
about: Chapter 6 · chips Lesson 2 of 6 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 135
---

# What does the chip wait for?

But the dials do not live inside the workers. They sit in the GPU's memory, its own workbench, a short trip away.

> Caption: For one token, what takes longer?

- Doing 16 billion multiply-and-adds
- Carrying the dials from the workbench to the workers
- They take about the same

What you just found

Each dial is stored in 16 bits, which is 2 bytes. Eight billion dials × 2 bytes = 16 gigabytes, carried to the workers for every single token. GPU memory moves about 3 terabytes a second, so that trip takes about 5 thousandths of a second: some 300 times longer than the maths. The workers spend almost all their time waiting.

> Principle 11The maths is cheap. Moving the numbers is the cost.
