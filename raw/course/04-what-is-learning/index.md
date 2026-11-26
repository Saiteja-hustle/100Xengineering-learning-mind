---
title: 4.1 Parameters: a memory that guesses · What is learning?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/04-what-is-learning/
file: c8/module-2/first-principles/04-what-is-learning/index.html
about: Chapter 4 · learning Lesson 1 of 11 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 162
---

# Parameters: a memory that guesses

**Why this matters:** Every AI feature you build calls a model like this. Here is what is inside it, and why it sometimes makes things up.

Every memory so far is exact. Ask a table of house sales about a house that was never sold and you get **not found**. An estate agent could still guess, from patterns in past sales. Draw the pattern as a line. A line is two numbers: how steep it is, and where it starts.

> Caption: Fit the line until the average mistake is under $25k. Then throw the sales away.

What you just found

Those two numbers are **parameters**. Picture each one as a dial. Start them random. Guess one house, check the real price, nudge the dials a little. Do that a million times. Then throw the sales away, and the line still prices a house nobody sold.

Everything in a language model is this line, scaled up.
