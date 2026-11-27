---
title: PostgreSQL
summary: The free, open-source SQL database Supabase runs; Lecture 8 moved storage from memory.txt to Postgres tables on Supabase.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# PostgreSQL

PostgreSQL is the free, open-source SQL database Supabase runs. [Lecture 8 notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)

## Why Lecture 8 picked it

- SQL-type, because your model maps straight onto it and it is easy to query. [Lecture 8 notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)
- It is what OpenAI runs on at 800 million users. [Lecture 8 notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)
- You can host it yourself and run the maintenance. With ten users, rent. [Lecture 8 notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)
- Supabase is to Postgres what Vercel is to servers: free up to 50,000 monthly active users and 500 MB. [Lecture 8 notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)

## How it is used

- A database is another machine at an address that answers the four dials: address, action, key, package. [Lecture 8 whiteboard, 09](../../raw/lectures/lecture-08-whiteboard.md#a-database-is-a-machine-at-an-address)
- SQL connects Python to Postgres, and `schema.sql` is the JSON schema of the database. [Lecture 8 notes, 09](../../raw/lectures/lecture-08-notes.md#09-from-the-whiteboard-to-tables)
- Types are the traffic police again: send a picture into a `text` column and the database refuses. SQL types are not Python types. [Lecture 8 notes, 09](../../raw/lectures/lecture-08-notes.md#09-from-the-whiteboard-to-tables)
- Groq thinks. Supabase remembers. Your server is a client to both. [Lecture 8 whiteboard, 09](../../raw/lectures/lecture-08-whiteboard.md#a-database-is-a-machine-at-an-address)

## Common mistake

- Letting an LLM tangle storage and business logic. Four file lines became one insert and `diagnose` did not change; tell your LLM this up front. [Lecture 8 notes, 10](../../raw/lectures/lecture-08-notes.md#10-steps-07-and-08--the-server-remembers)

See also: [Lecture 8](../lectures/lecture-08.md), [RLS](rls.md), [Race condition](race-condition.md), [SDK](sdk.md)
