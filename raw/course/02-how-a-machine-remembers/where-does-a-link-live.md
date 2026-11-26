---
title: 2.4 Tables, rows and links · How does a machine remember?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/02-how-a-machine-remembers/where-does-a-link-live
file: c8/module-2/first-principles/02-how-a-machine-remembers/where-does-a-link-live.html
about: Chapter 2 · memory Lesson 4 of 7 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 266
---

# Tables, rows and links

In [Lecture 6](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes), `memory.txt` kept everything in one file, so finding one chat meant reading all of it. Split it instead. Each kind of **thing** (users, conversations, messages) gets a table. Each **fact** about a thing is a column. Each single thing is a row, numbered by an `id` that never repeats. That leaves the **links** between things.

> Caption: Try both places for the link. Send two messages each way.

What you just found

Put one number on the **many side**. The list grows with every message, and the whole row is written again each time: a slow write (lesson 2.2) that keeps getting longer. A message belongs to only one conversation, so one cell on it holds the 7, and nothing grows.

| id | conversation_id | text |
| --- | --- | --- |
| 102 | 7 | plan for mon? |
| 103 | 5 | on it |
| 104 | 7 | sounds good |

`id` is each row's **key**. `conversation_id` holds another row's key, so it is a **pointer** (formally, a foreign key). You never save the list. You ask for every message whose conversation_id is 7.

Both sides many? A workflow uses many tools, and a tool sits in many workflows. No single cell can hold that, so a third table keeps one row per pair.

On its own, "sounds good" means nothing. The 7 says which conversation to read it in, the way 65 says read this as A.

> Principle 3A little data says how to read the rest.
