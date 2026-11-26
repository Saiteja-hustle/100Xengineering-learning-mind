---
title: 2.5 SQL: say what you want · How does a machine remember?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/02-how-a-machine-remembers/sql-say-what-you-want
file: c8/module-2/first-principles/02-how-a-machine-remembers/sql-say-what-you-want.html
about: Chapter 2 · memory Lesson 5 of 7 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 99
---

# SQL: say what you want

In 1970 Edgar Codd, a researcher at IBM, proposed a new way to ask a database for things: do not tell the machine how to search. Tell it what you want.

| You want | You write |
| --- | --- |
| The text of every message in conversation 7 | `SELECT text FROM messages WHERE conversation_id = 7` |

That language is **SQL**. Read it as plain words: select the text, from the messages table, where the pointer says conversation 7. The database works out how to find the rows.
