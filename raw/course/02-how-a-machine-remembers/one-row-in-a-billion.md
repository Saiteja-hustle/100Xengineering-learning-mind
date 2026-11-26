---
title: 2.6 Indexes: one row in a billion · How does a machine remember?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/02-how-a-machine-remembers/one-row-in-a-billion
file: c8/module-2/first-principles/02-how-a-machine-remembers/one-row-in-a-billion.html
about: Chapter 2 · memory Lesson 6 of 7 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 115
---

# Indexes: one row in a billion

The database has to find every message in conversation 7. With a billion rows, how does it do that without reading every one?

> Caption: Find the number in 5 looks or fewer.

What you just found

The sorted copy is an **index**. Start in the middle and halve what is left each time. Add signposts above it, each pointing to a thousand more, and one hop reaches a thousand rows, two hops a million, three a billion. (Engineers call this shape a B-tree.)

The price: every save now happens twice, once in the table and once in the index.

> Principle 4Faster reading means a second copy.
