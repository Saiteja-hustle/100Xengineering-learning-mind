---
title: ER diagram
summary: Entities and relationships: things and links, drawn; Lecture 8's users, workflows, diagnoses with one to many and one to one links.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# ER diagram

An ER diagram is entities and relationships: things and links, drawn. [Lecture 8 notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)

## How Lecture 8 got there

- Start from the Modelling Lab, then store the least that tests the hypothesis: a user, a workflow, a diagnosis. [Lecture 8 notes, 04](../../raw/lectures/lecture-08-notes.md#04-what-is-worth-storing)
- Each gets an `id` and a `created_at`, because two users can both be called Mira. [Lecture 8 notes, 04](../../raw/lectures/lecture-08-notes.md#04-what-is-worth-storing)
- User to workflow: one to many. Workflow to diagnosis: one to one, for now. [Lecture 8 notes, 04](../../raw/lectures/lecture-08-notes.md#04-what-is-worth-storing)
- The link is the `user_id` on the workflow. No name matching. [Lecture 8 notes, 04](../../raw/lectures/lecture-08-notes.md#04-what-is-worth-storing)
- The industry calls this an ER diagram. Entities are things, relationships are links. [Lecture 8 notes, 04](../../raw/lectures/lecture-08-notes.md#04-what-is-worth-storing)

## What it is for

- It maps straight onto tables: thing to table, fact to column, link to foreign key, id to primary key. [Lecture 8 notes, 09](../../raw/lectures/lecture-08-notes.md#09-from-the-whiteboard-to-tables)
- Supabase's Schema Visualizer draws your ER diagram back: the same three boxes, the same lines. [Lecture 8 notes, 09](../../raw/lectures/lecture-08-notes.md#09-from-the-whiteboard-to-tables)
- Knowledge graphs, second brains and LLM wikis all grow from this same first principle. [Lecture 8 notes, 04](../../raw/lectures/lecture-08-notes.md#04-what-is-worth-storing)

## Common mistake

- Guessing whether a workflow should allow several diagnoses. Run both with your ten users and keep the cheaper one unless users need the other. [Lecture 8 notes, 04](../../raw/lectures/lecture-08-notes.md#04-what-is-worth-storing)

See also: [Lecture 8](../lectures/lecture-08.md), [PostgreSQL](postgresql.md)
