---
title: Chapter 3: Can you trust a machine?
summary: Course chapter 3 (trust, 6 lessons, about 15 min): write-ahead log, ACID, what saved means (201 Created), leader and follower, system of record, Principles 5 and 6.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Chapter 3: Can you trust a machine?

Chapter 3 of From Sand to Language Models, "trust": 6 lessons, about 15 min. [Course page, The course](../../raw/course/index.md#the-course)

It answers: the screen says "saved", one second later the power dies; is it saved? [Course page, The course](../../raw/course/index.md#the-course)

When your app tells someone "saved", this chapter is what makes that true. [3.1](../../raw/course/03-can-you-trust-a-machine/index.md)

## The lessons, in order

- [3.1 The journal: saving two changes safely](../../raw/course/03-can-you-trust-a-machine/index.md): write one line in a journal first, then change the rows. After a crash a journal line is either whole or visibly torn. A database calls its journal the write-ahead log.
- [3.1, Principle 5](../../raw/course/03-can-you-trust-a-machine/index.md): Record the change in one place before changing anything else.
- [3.2 Four promises a database makes](../../raw/course/03-can-you-trust-a-machine/four-promises.md): all or nothing (Atomicity), no rule is ever broken (Consistency), no one overwrites anyone (Isolation), done means stored (Durability). Together: ACID.
- [3.3 What "saved" means](../../raw/course/03-can-you-trust-a-machine/what-saved-means.md): show, save, confirm. Only after the journal line reaches the disk does the server reply `201 Created`, and the clock turns into the saved mark.
- [3.4 Copies and one original](../../raw/course/03-can-you-trust-a-machine/copies-and-one-original.md): every save goes to the leader, which sends its journal to a follower that replays it. For a moment the follower can show the old name.
- [3.4, Principle 6](../../raw/course/03-can-you-trust-a-machine/copies-and-one-original.md): Keep one original. Every copy can be thrown away and remade.
- [3.5 Growing past one machine](../../raw/course/03-can-you-trust-a-machine/growing-past-one-machine.md): split the data; when the cable is cut, show what this copy last heard or make the customer wait, with no third option; keep a warehouse copy for reports.
- [3.6 Check yourself](../../raw/course/03-can-you-trust-a-machine/check-yourself.md): questions on the chapter. Show "saved" only after the server replies `201 Created`.

## Words it names

- ACID: four promises: all or nothing, no rule broken, no overwrites, done means stored. [3.6](../../raw/course/03-can-you-trust-a-machine/check-yourself.md)
- Write-ahead log: a journal line written before the real change. [3.6](../../raw/course/03-can-you-trust-a-machine/check-yourself.md)
- Server: the computer, somewhere else, that runs your app and keeps its data. [3.6](../../raw/course/03-can-you-trust-a-machine/check-yourself.md)
- Leader, follower: the machine that takes all saves, and a copy that replays its journal. [3.6](../../raw/course/03-can-you-trust-a-machine/check-yourself.md)
- System of record: the one original every copy is made from. [3.6](../../raw/course/03-can-you-trust-a-machine/check-yourself.md)

See also: [About the course](about-the-course.md), [Chapter 2](02-how-a-machine-remembers.md), [Chapter 4](04-what-is-learning.md), [Lecture 6](../lectures/lecture-06.md)
