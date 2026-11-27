---
title: Domain knowledge
summary: Domain knowledge: knowing your data's things well enough to label them. Lecture 13: needed for labels, schemas and LLM-written SQL.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Domain knowledge

Domain knowledge is "Knowing the things in your data well enough to label them." [Lecture 13 notes, 08](../../raw/lectures/lecture-13-notes.md#08-tool-call-or-rag)

## How Lecture 13 derived it

- The labels came easily because you know this course. Could you write phone filters without knowing phones? No. [Lecture 13 notes, 07](../../raw/lectures/lecture-13-notes.md#07-to-label-it-know-the-domain)
- The method is from Lecture 6: name the things, what each one has, and how they connect. That is a domain model. [Lecture 13 notes, 07](../../raw/lectures/lecture-13-notes.md#07-to-label-it-know-the-domain)

## What it is used for

- Turn the domain model into tables, and a question can become a query. [Lecture 13 notes, 07](../../raw/lectures/lecture-13-notes.md#07-to-label-it-know-the-domain)
- LLMs write SQL very well when they can see the schema; the server runs it on the database, here Supabase. [Lecture 13 notes, 07](../../raw/lectures/lecture-13-notes.md#07-to-label-it-know-the-domain)
- The limit: SQL needs structured data. Chat messages have no structure. [Lecture 13 notes, 07](../../raw/lectures/lecture-13-notes.md#07-to-label-it-know-the-domain)

## Common mistake

- Expecting the LLM to choose how to fetch your data: "It does not know what good looks like in your data. You do." [Lecture 13 notes, 07](../../raw/lectures/lecture-13-notes.md#07-to-label-it-know-the-domain)

See also: [Label](label.md), [Lecture 13](../lectures/lecture-13.md)
