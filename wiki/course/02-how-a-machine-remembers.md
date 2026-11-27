---
title: Chapter 2: How does a machine remember?
summary: Course chapter 2 (memory, 7 lessons, about 18 min): RAM, storage, file system, tables, keys, pointers, SQL, indexes, Principles 2 to 4.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Chapter 2: How does a machine remember?

Chapter 2 of From Sand to Language Models, "memory": 7 lessons, about 18 min. [Course page, The course](../../raw/course/index.md#the-course)

It answers: we built a machine that computes; where does it write things down, and how does it find them again? [Course page, The course](../../raw/course/index.md#the-course)

Your app's database stands on this chapter: fast memory, lasting storage, tables, and finding one row fast. [2.1](../../raw/course/02-how-a-machine-remembers/index.md)

## The lessons, in order

- [2.1 RAM and storage: the workbench forgets](../../raw/course/02-how-a-machine-remembers/index.md): every memory does three jobs: write, store, read. RAM is fast but wiped when the power goes; storage holds on without power, and it is slow to write.
- [2.1](../../raw/course/02-how-a-machine-remembers/index.md): same gate: used as a switch it computes, used as a trap it remembers.
- [2.2 How slow is storage?](../../raw/course/02-how-a-machine-remembers/slow-down-time.md): stretch the clock until one tick takes one second, and a write to a spinning disk takes 1 year. So a chat app shows your message from the workbench and saves it in the background.
- [2.2, Principle 2](../../raw/course/02-how-a-machine-remembers/slow-down-time.md): Fast memory forgets. Lasting memory lags.
- [2.3 A contents page for the disk](../../raw/course/02-how-a-machine-remembers/a-card-that-says-where-things-are.md): a disk is one long row of numbered blocks. A list of names and block numbers, like the contents page of a book, is a file system.
- [2.4 Tables, rows and links](../../raw/course/02-how-a-machine-remembers/where-does-a-link-live.md): each kind of thing gets a table, each fact a column, each single thing a row with an id that never repeats. Put the link as one number on the many side.
- [2.4](../../raw/course/02-how-a-machine-remembers/where-does-a-link-live.md): both sides many, like workflows and tools? A third table keeps one row per pair.
- [2.4, Principle 3](../../raw/course/02-how-a-machine-remembers/where-does-a-link-live.md): A little data says how to read the rest.
- [2.5 SQL: say what you want](../../raw/course/02-how-a-machine-remembers/sql-say-what-you-want.md): in 1970 Edgar Codd at IBM proposed telling the database what you want, not how to search. `SELECT text FROM messages WHERE conversation_id = 7`.
- [2.6 Indexes: one row in a billion](../../raw/course/02-how-a-machine-remembers/one-row-in-a-billion.md): a sorted copy plus signposts: one hop reaches a thousand rows, two a million, three a billion (a B-tree). The price: every save happens twice.
- [2.6, Principle 4](../../raw/course/02-how-a-machine-remembers/one-row-in-a-billion.md): Faster reading means a second copy.
- [2.7 Check yourself](../../raw/course/02-how-a-machine-remembers/check-yourself.md): questions on the chapter, tied to the Lecture 6 tables, pointers and storage box (box 7).

## Words it names

- RAM: the workbench next to the processor. Fast, wiped when the power goes. [2.7](../../raw/course/02-how-a-machine-remembers/check-yourself.md)
- Storage: flash or disk. Holds on without power, slow to write. [2.7](../../raw/course/02-how-a-machine-remembers/check-yourself.md)
- File system: a contents page of names and block numbers that says where each file sits on the disk. [2.7](../../raw/course/02-how-a-machine-remembers/check-yourself.md)
- Table, column, row: a kind of thing, a fact about it, one thing. [2.7](../../raw/course/02-how-a-machine-remembers/check-yourself.md)
- Key: a row's id. It never repeats. [2.7](../../raw/course/02-how-a-machine-remembers/check-yourself.md)
- Pointer (foreign key): a column on the many side that holds another row's key. [2.7](../../raw/course/02-how-a-machine-remembers/check-yourself.md)
- SQL: a language for saying what you want, not how to find it. [2.7](../../raw/course/02-how-a-machine-remembers/check-yourself.md)
- Index: a sorted second copy of one column, with signposts, for fast lookup. [2.7](../../raw/course/02-how-a-machine-remembers/check-yourself.md)

See also: [About the course](about-the-course.md), [Chapter 1](01-sand-to-screen.md), [Chapter 3](03-can-you-trust-a-machine.md), [Lecture 6](../lectures/lecture-06.md)
