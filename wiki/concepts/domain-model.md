---
title: Domain model
summary: Domain model (Lecture 6): the smallest description of your user's world that still answers the product's questions; things, facts and links become tables, columns, pointers.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Domain model

A domain model is "the smallest description of your user's world that still answers the product's questions." Building one is domain modelling. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)

## How Lecture 6 derived it

- Aarav's app forgets. `memory.txt` stored one shape, who, what, when, but his app needs conversations, workflows and every plan each workflow got. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
- "What is worth storing?" splits into three questions: what are the things, what does each thing have, how do they connect. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
- Things become tables, facts become columns, links become pointers. Paper first, no tool yet. [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#three-questions-things-facts-links)

## The three questions

- A thing passes the test: the app can create, read, update and delete one on its own, and there can be many. A conversation passes; "9:12 am" fails, so it is a fact. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
- A fact is what you need to recreate one of the thing. For a message: who said it, what, and when. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
- A link gets its shape from two questions asked both ways: one-to-many, many-to-many (a third table) or one-to-one. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
- What the product does with a word decides: tone is a fact on a plan today, but a thing if users could save named tones. [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)

## When it is done

- The model is done when it answers your questions, not when it looks tidy. [Lecture 6 notes, 12](../../raw/lectures/lecture-06-notes.md#12-aaravs-model)
- Then try to create a wrong state and make sure the model refuses it. [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#done-means-it-answers-the-questions)
- Aarav's model has eight tables: users, conversations, messages, attachments, workflows, diagnoses, tools, workflow_tools. [Lecture 6 notes, 12](../../raw/lectures/lecture-06-notes.md#12-aaravs-model)

## Common mistake

- "The most common beginner move is splitting into too many tables." The create, read, update, delete test is how you refuse. [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#is-it-a-thing-the-create-read-update-delete-test)
- "A list in a cell means a missing table." [Lecture 6 practice set, 04](../../raw/practice/lecture-06-practice-set.md#04-rules)

See also: [Lecture 6](../lectures/lecture-06.md), [Key](key.md), [Pointer](pointer.md), [Storage](storage.md), [CRUD](crud.md)
