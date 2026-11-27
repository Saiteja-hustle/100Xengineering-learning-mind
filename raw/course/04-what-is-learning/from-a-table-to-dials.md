---
title: 4.5 From a table to dials · What is learning?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/04-what-is-learning/from-a-table-to-dials
file: c8/module-2/first-principles/04-what-is-learning/from-a-table-to-dials.html
about: Chapter 4 · learning Lesson 5 of 11 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 108
---

# From a table to dials

So do what worked for the houses: swap the table for dials.

- Tokens go in. Out comes a chance for every possible next token, even after words it has never seen together. That wall of dials is a **model**.
- Each dial scales the number coming in. Between the dials sits a cut-off: anything below zero becomes zero. Without cut-offs, a billion scalings would still only draw a straight line. The cut-offs let it bend.
- Then it picks one token: usually the likeliest, sometimes a roll of the dice. That is why the same question can get two different answers.
