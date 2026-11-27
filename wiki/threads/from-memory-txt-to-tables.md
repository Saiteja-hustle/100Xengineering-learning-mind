---
title: From memory.txt to tables
summary: How Aarav's app learned to remember: memory.txt (L6), the file dies on Vercel (L7, L8), Supabase tables (L8), then context, tools, search (L10 to L14).
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# From memory.txt to tables

The model never learns to remember. The system around it does: "The model still remembers nothing. Your system does." [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#tuesday-again-with-storage)

## Lecture 3: the first sign

- A search box has "no memory, no context"; chat won because it holds context. [Lecture 3 notes, 09](../../raw/lectures/lecture-03-notes.md#09-the-vote-that-lost)

## Lecture 6: it forgets, so keep a file

- Tuesday: Aarav types "I implemented the plan, but hit a problem." A 200 comes back; the model has no idea which plan. [Lecture 6 notes, 04](../../raw/lectures/lecture-06-notes.md#04-aaravs-app-forgets)
- "Memory dies. Storage survives." Storage sits outside the app, on disk. [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#memory-dies-storage-survives)
- The fix, without saying "database": keep a `memory.txt`; after every reply write who said what, with the date and time; send the file with the next prompt. [Lecture 6 notes, 05](../../raw/lectures/lecture-06-notes.md#05-derive-it-before-you-name-it)
- "Start with the file and move up only when it breaks." [Lecture 6 notes, 05](../../raw/lectures/lecture-06-notes.md#05-derive-it-before-you-name-it)
- The file and the key live on your server: on the user's machine the user can wipe it and anyone can read it. [Lecture 6 notes, 06](../../raw/lectures/lecture-06-notes.md#06-where-does-storage-live)
- "`memory.txt` stored one shape: who, what, when." [Lecture 6 notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
- Eight tables and their pointers, kept outside the app: "That is a **database**." [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#storage-with-a-shape-has-a-name)

## Lecture 7: the file dies

- After step 04 the server "forgets every plan the moment it answers." [Lecture 7 notes, 09](../../raw/lectures/lecture-07-notes.md#09-step-04--gradio-becomes-a-client-tonight)
- "The file dies." Plans saved to `memory.txt` work locally and fail on Vercel. [Lecture 7 notes, 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)

## Lecture 8: tables in Supabase

- Step 05, `memory.txt` in four lines: read the file, run `diagnose`, build a line with time, workflow and plan, write it all back. Most people missed the timestamp. [Lecture 8 notes, 05](../../raw/lectures/lecture-08-notes.md#05-step-05--memorytxt-in-four-steps)
- Where a file breaks: 60,000 lines for 100 users, two writers at once (a race condition), a small machine returning 500 to everyone. [Lecture 8 notes, 06](../../raw/lectures/lecture-08-notes.md#06-where-a-file-breaks-and-where-it-does-not)
- Deployed, step 05 fails anyway: "Vercel's file system is read-only, so the write fails with a 500." [Lecture 8 whiteboard](../../raw/lectures/lecture-08-whiteboard.md#a-file-is-enough-until-people-write-at-once)
- PostgreSQL, rented from Supabase, reached with the same four dials: address, action, key, package. [Lecture 8 notes, 08](../../raw/lectures/lecture-08-notes.md#08-the-same-four-dials)
- Modelling Lab to database: thing to table, fact to column, link to foreign key, id to primary key. [Lecture 8 notes, 09](../../raw/lectures/lecture-08-notes.md#09-from-the-whiteboard-to-tables)
- "Four file lines became one insert." `diagnose` and the route did not change. [Lecture 8 notes, 10](../../raw/lectures/lecture-08-notes.md#10-steps-07-and-08--the-server-remembers)

## Lectures 10 to 14: getting the right data to the model

- Lecture 10: **context** is "the data that reaches the model inside its context window"; automating the paste needs a data source and a bridge. [Lecture 10 notes, 04](../../raw/lectures/lecture-10-notes.md#04-trained-never-to-say-no), [Lecture 10 notes, 07](../../raw/lectures/lecture-10-notes.md#07-automating-the-paste-a-data-source-and-a-bridge)
- Lecture 11: pasting a sheet is repetitive, error-prone, stale and does not scale; a server fetches from the trusted source when a question needs it. [Lecture 11 notes, 03](../../raw/lectures/lecture-11-notes.md#03-priyas-shop-the-paste-problem)
- Lecture 11: "If it doesn't reach the LLM, the LLM can't use it." [Lecture 11 notes, 05](../../raw/lectures/lecture-11-notes.md#05-what-reaches-the-llm)
- Lecture 12: a tool, `get_lectures(track)`, reads the curriculum sheet when the model asks. [Lecture 12 notes, 01](../../raw/lectures/lecture-12-notes.md#01-step-1-the-function)
- Lecture 13: retrieve, augment, generate. "Swap the sheet for Supabase and step 1 is still retrieval." [Lecture 13 notes, 01](../../raw/lectures/lecture-13-notes.md#01-name-the-three-steps)
- Lecture 13: with tables from your Lecture 6 domain model, the LLM writes SQL and the server runs it on Supabase. [Lecture 13 notes, 07](../../raw/lectures/lecture-13-notes.md#07-to-label-it-know-the-domain)
- Lecture 14: search 183 passages, send the best 3. Their embeddings fit a plain file; Supabase's pgvector waits for a real limit. [Lecture 14 notes, 01](../../raw/lectures/lecture-14-notes.md#01-the-pile-and-the-ten-questions), [Lecture 14 notes, 08](../../raw/lectures/lecture-14-notes.md#08-do-you-need-a-vector-database)

See also: [Storage](../concepts/storage.md), [Race condition](../concepts/race-condition.md), [PostgreSQL](../concepts/postgresql.md), [Context](../concepts/context.md), [Retrieval-augmented generation](../concepts/retrieval-augmented-generation.md), [Lecture 6](../lectures/lecture-06.md), [Lecture 8](../lectures/lecture-08.md)
