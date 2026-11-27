---
title: Pointer (foreign key)
summary: Pointer (Lecture 6): a column on the many side holding another row's id; the three link shapes and the third table for many-to-many.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Pointer (foreign key)

A pointer is "A column on the many side holding another row's id." The formal word is foreign key. [Lecture 6 notes, 10](../../raw/lectures/lecture-06-notes.md#10-keys-and-pointers)

## How Lecture 6 derived it

- To find a link's shape, ask two questions both ways: can one conversation have many messages? Yes. Can one message sit in many conversations? No. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
- Why the many side? A cell holds one value. Each message is in one conversation, so `conversation_id = 7` on a message means "I belong to conversation 7". [Lecture 6 notes, 10](../../raw/lectures/lecture-06-notes.md#10-keys-and-pointers)
- The rule to carry: "the many side points back". [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#how-do-they-connect-three-shapes)

## Three shapes

- One-to-many: most links. Many-to-many: both answers yes, so a third table. One-to-one: both no, rare, often one table. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
- Third table: a workflow uses many tools and Jira appears in many workflows, so `workflow_tools` holds one row per pairing. [Lecture 6 notes, 10](../../raw/lectures/lecture-06-notes.md#10-keys-and-pointers)
- Facts about the pairing, such as how often, live on that row. [Lecture 6 notes, 10](../../raw/lectures/lecture-06-notes.md#10-keys-and-pointers)

## Common mistakes

- "… points the wrong way": the one side carries a pointer, such as a `pet_id` on owners. Remove it; the many side already carries the link. [Lecture 6 troubleshooting, 01](../../raw/lectures/lecture-06-troubleshooting.md#01-the-crosses-you-should-expect)
- "… should be a pointer to …": a name alone does not make a link. Tick points to and pick the table. [Lecture 6 troubleshooting, 01](../../raw/lectures/lecture-06-troubleshooting.md#01-the-crosses-you-should-expect)

See also: [Key](key.md), [Domain model](domain-model.md), [Lecture 6](../lectures/lecture-06.md)
