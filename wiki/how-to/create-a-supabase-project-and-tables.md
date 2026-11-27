---
title: Create a Supabase project and tables
summary: Steps from Lecture 8: sign in to Supabase, make a project, find the URL and keys, run schema.sql, set the env variables.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Create a Supabase project and tables

The steps Lecture 8 used to rent a Postgres database and give your server its address and key. [Lecture 8 notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)

1. Sign in at supabase.com. GitHub login is easiest. [Lecture 8 notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)
2. New organisation: any name, Personal, Free plan. [Lecture 8 notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)
3. New project: a name and a database password you save somewhere. Leave the rest, including the region it picks for you. [Lecture 8 notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)
4. Wait for it to come up. [Lecture 8 notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)
5. The address is the Project URL, under Settings, Data API. The key is under Settings, API keys: the secret key, on your server only. [Lecture 8 notes, 08](../../raw/lectures/lecture-08-notes.md#08-the-same-four-dials)
6. Paste `schema.sql` into the SQL Editor and run it once. Or Table Editor, New table: add each column and its type, then Add foreign key to link it. [Lecture 8 notes, 09](../../raw/lectures/lecture-08-notes.md#09-from-the-whiteboard-to-tables)
7. Check it: the Schema Visualizer draws your ER diagram back. [Lecture 8 notes, 09](../../raw/lectures/lecture-08-notes.md#09-from-the-whiteboard-to-tables)
8. Copy `.env.example` to `.env` and fill `GROQ_API_KEY`, `SUPABASE_URL`, `SUPABASE_SERVICE_KEY`. [Lecture 8 notes, 10](../../raw/lectures/lecture-08-notes.md#10-steps-07-and-08--the-server-remembers)
9. On Vercel, add the same two variables under Settings, Environment Variables, exact names from `.env`. Redeploy. [Lecture 8 notes, 10](../../raw/lectures/lecture-08-notes.md#10-steps-07-and-08--the-server-remembers)

Never put the secret key in a browser: it can read and write everything. [Lecture 8 notes, 08](../../raw/lectures/lecture-08-notes.md#08-the-same-four-dials)

See also: [Lecture 8](../lectures/lecture-08.md), [PostgreSQL](../concepts/postgresql.md), [RLS](../concepts/rls.md)
