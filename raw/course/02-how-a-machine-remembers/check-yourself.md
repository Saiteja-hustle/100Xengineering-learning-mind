---
title: 2.7 Check yourself · How does a machine remember?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/02-how-a-machine-remembers/check-yourself
file: c8/module-2/first-principles/02-how-a-machine-remembers/check-yourself.html
about: Chapter 2 · memory Lesson 7 of 7 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 358
---

# Check yourself

Answer each one in your head, then open it.

**RAM does two of the three jobs well. Which one does it fail?**

Store. The buckets leak, and with no power nobody tops them up.

**Why does a chat app show your message before it is saved?**

The workbench is fast and storage is slow, so it shows from the workbench and saves in the background.

**A user has many conversations. Which table gets the link, and what goes in it?**

Conversations, the many side. Each conversation row gets `user_id`: one number, the key of the user it belongs to.

**Name three places where a little data says how to read the rest.**

65 means A, the contents page of block numbers, and the conversation_id that says which conversation a message belongs to.

**What do you pay for an index?**

A second copy to keep, and every save happens twice.

**Words you now own**

- **RAM**: The workbench next to the processor. Fast, wiped when the power goes.
- **Storage**: Flash or disk. Holds on without power, slow to write.
- **File system**: A contents page of names and block numbers that says where each file sits on the disk.
- **Table, column, row**: A kind of thing, a fact about it, one thing.
- **Key**: A row's id. It never repeats.
- **Pointer (foreign key)**: A column on the many side that holds another row's key.
- **SQL**: A language for saying what you want, not how to find it.
- **Index**: A sorted second copy of one column, with signposts, for fast lookup.

## In your build

- Things, facts and links are what you modelled in [Lecture 6](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes). `conversation_id` on each message is a pointer, like the ones you placed in Level 3.
- Your tables live in the storage box (box 7) on your [Lecture 6](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s07) HLD. That box is lasting memory. What your page shows before the save comes back is the workbench.
- "Rows for facts, files for bytes" ([Lecture 6](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s11)): a screenshot is a file the contents page finds on the disk, and its row keeps only the link.
