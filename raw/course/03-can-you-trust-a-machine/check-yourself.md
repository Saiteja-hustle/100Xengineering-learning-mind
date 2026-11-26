---
title: 3.6 Check yourself · Can you trust a machine?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/03-can-you-trust-a-machine/check-yourself
file: c8/module-2/first-principles/03-can-you-trust-a-machine/check-yourself.html
about: Chapter 3 · trust Lesson 6 of 6 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 254
---

# Check yourself

Answer each one in your head, then open it.

**Why is one journal line safer than editing the rows directly?**

It is written in one place, so after a crash it is either whole or visibly torn, and the machine can finish what it says.

**A message appears on your screen. Is it safe?**

Not yet. It is safe when the server has written its journal line to disk and said so: the saved mark.

**The network between two copies is cut. What are the only two choices?**

Show what this copy last heard, which may be old, or make the customer wait.

**Words you now own**

- **ACID**: Four promises: all or nothing, no rule broken, no overwrites, done means stored.
- **Write-ahead log**: A journal line written before the real change.
- **Server**: The computer, somewhere else, that runs your app and keeps its data.
- **Leader, follower**: The machine that takes all saves, and a copy that replays its journal.
- **System of record**: The one original every copy is made from.

## In your build

- Make the storage box (box 7) on your [Lecture 6](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s07) HLD a database, and it keeps these promises for you: all or nothing, and done means stored.
- Show "saved" only after the server replies `201 Created`. Until then it is the bubble with the small clock.
- Your database is the original. A copy, like a spreadsheet export or a cache, can always be thrown away and remade from it.
