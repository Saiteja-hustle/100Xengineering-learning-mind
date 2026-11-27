---
title: Decide what your app stores
summary: How to model your app's storage the Lecture 6 way: questions first, then things, facts, links, pointers, history rows, files, and a check.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Decide what your app stores

The Lecture 6 steps for filling your HLD's storage box, as in Level 7 of the Modelling Lab. [Lecture 6 lab](../../raw/lectures/lecture-06-modelling-lab.md#l7-your-model)

1. Write three questions your data must answer. Whatever they need is worth storing. [Lecture 6 lab](../../raw/lectures/lecture-06-modelling-lab.md#l7-your-model)
2. Find the things: can the app create, read, update and delete it on its own, and can there be many? Each gets a table. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
3. List the facts you need to recreate one. Each is a column. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
4. Give each table an `id` key. [Lecture 6 notes, 10](../../raw/lectures/lecture-06-notes.md#10-keys-and-pointers)
5. For each link, ask one or many, both ways. Put the pointer on the many side, or add a third table if both are many. [Lecture 6 notes, 10](../../raw/lectures/lecture-06-notes.md#10-keys-and-pointers)
6. If the product must remember what was true before, make it a row with a time on it. [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#history-is-a-row-not-a-cell)
7. Put bytes in file storage and keep the link in a row. Write "none" if your app stores no files. [Lecture 6 lab](../../raw/lectures/lecture-06-modelling-lab.md#rows-or-files-for-your-app)
8. Trace each of your three questions along the pointers. [Lecture 6 lab](../../raw/lectures/lecture-06-modelling-lab.md#before-calling-it-done)
9. Try to create a wrong state, such as a message with no conversation, and make sure the model refuses it. [Lecture 6 lab](../../raw/lectures/lecture-06-modelling-lab.md#before-calling-it-done)

See also: [Domain model](../concepts/domain-model.md), [Pointer](../concepts/pointer.md), [Lecture 6](../lectures/lecture-06.md)
