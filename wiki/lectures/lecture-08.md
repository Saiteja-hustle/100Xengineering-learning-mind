---
title: Lecture 8: End to end MVP
summary: Lecture 8 (Sat 17 Oct 2026, code track): storage moves from memory.txt to Postgres tables on Supabase; race condition, four dials, RLS.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 8: End to end MVP

Lecture 8, End to end MVP, was on Sat 17 Oct 2026, 6 pm IST, for the code track. [overview](../../raw/lectures/lecture-08-overview.md#end-to-end-mvp)

The question: the Lecture 7 API is on Vercel, so how does it learn to remember, first in a file, then in a database? [notes, 01](../../raw/lectures/lecture-08-notes.md#01-the-lecture-in-one-line)

The sheet gives both tracks "8. End to end MVP build and deploy" that day, with different tools: Gradio, FastAPI, Supabase, Render (code); Antigravity, Supabase, Vercel (no-code). [code sheet](../../raw/sheet/code-track.md#sat-17-oct-2026--8-end-to-end-mvp-build-and-deploy), [no-code sheet](../../raw/sheet/no-code-track.md#sat-17-oct-2026--8-end-to-end-mvp-build-and-deploy)

## What happened, in order

- Local first: `uvicorn api.index:app --reload`, Gradio posts to `http://127.0.0.1:8000/api/diagnose`; production changes only the address. [notes, 02](../../raw/lectures/lecture-08-notes.md#02-local-first-then-production)
- Vercel has no terminal: a 404 or 500 shows up first in the Logs tab. [notes, 03](../../raw/lectures/lecture-08-notes.md#03-read-the-logs-on-someone-elses-machine)
- Store the least that tests the bet: a user, a workflow, a diagnosis. [notes, 04](../../raw/lectures/lecture-08-notes.md#04-what-is-worth-storing)
- User to workflow is one to many; workflow to diagnosis is one to one, for now; the link is the `user_id` on the workflow. [notes, 04](../../raw/lectures/lecture-08-notes.md#04-what-is-worth-storing)
- Step 05, `memory.txt`: read the file, run `diagnose`, build a line with time, workflow and plan, write it all back. The step most people missed was the timestamp. [notes, 05](../../raw/lectures/lecture-08-notes.md#05-step-05--memorytxt-in-four-steps)
- Where a file breaks: two writers at once lose a plan (a race condition), and a small machine runs out of memory and returns 500 to everyone. [notes, 06](../../raw/lectures/lecture-08-notes.md#06-where-a-file-breaks-and-where-it-does-not)
- Deployed, step 05 fails anyway: Vercel's file system is read-only, so the write fails with a 500. [whiteboard, 08](../../raw/lectures/lecture-08-whiteboard.md#a-file-is-enough-until-people-write-at-once)
- Storage moved to PostgreSQL rented from Supabase, called with the same four dials: address, action, key, package. [notes, 08](../../raw/lectures/lecture-08-notes.md#08-the-same-four-dials)
- The Modelling Lab became tables: thing to table, fact to column, link to foreign key, id to primary key, via `schema.sql`. [notes, 09](../../raw/lectures/lecture-08-notes.md#09-from-the-whiteboard-to-tables)
- Four file lines became one insert; `diagnose` and the FastAPI route did not change. [notes, 10](../../raw/lectures/lecture-08-notes.md#10-steps-07-and-08--the-server-remembers)
- Gradio was replaced by a text box, a button and one fetch. [whiteboard, 16](../../raw/lectures/lecture-08-whiteboard.md#rip-off-gradio-a-text-box-a-button-one-fetch)
- Without RLS, one `select *` returns Aarav's workflows to anyone with the URL and a key. [notes, 11](../../raw/lectures/lecture-08-notes.md#11-whose-row-is-this)

## Numbers to remember

- 100 users, 10 workflows a day, 60 days: 60,000 lines. [notes, 06](../../raw/lectures/lecture-08-notes.md#06-where-a-file-breaks-and-where-it-does-not)
- A file is fine for one user, under about ten operations a day, a fixed window. [notes, 06](../../raw/lectures/lecture-08-notes.md#06-where-a-file-breaks-and-where-it-does-not)
- The logged request: 2.77 seconds, status 200. [notes, 03](../../raw/lectures/lecture-08-notes.md#03-read-the-logs-on-someone-elses-machine)
- The bet: 6 of 10 early-career people map one repeated workflow and build an app. [notes, 04](../../raw/lectures/lecture-08-notes.md#04-what-is-worth-storing)
- Supabase is free up to 50,000 monthly active users and 500 MB. [notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)
- OpenAI runs on PostgreSQL at 800 million users. [notes, 07](../../raw/lectures/lecture-08-notes.md#07-postgres-rented-from-supabase)

## Words it introduced

- localhost: `127.0.0.1`, this machine. [notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)
- uvicorn: the server that runs a FastAPI app on your laptop. [notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)
- ER diagram: things and links, drawn. [notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)
- race condition: two writers at once, and one write is lost. [notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)
- PostgreSQL: the free, open-source SQL database Supabase runs. [notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)
- SDK: a library that wraps an API in functions. [notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)
- RLS: a policy on which rows each user can read or write. [notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)

## After the lecture

- Done equals: a classmate opens your URL, gets a plan, refreshes, the plan is still there, finds no key in the Network tab, and posts "verified". [overview, 03](../../raw/lectures/lecture-08-overview.md#done-equals)
- Build your own app through the eight steps of the c8-db repository. [whiteboard, 20](../../raw/lectures/lecture-08-whiteboard.md#five-steps-then-a-classmate-says-verified)
- Next came the hackathon. [notes, 13](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)

## Pages

- Overview: https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/ [raw](../../raw/lectures/lecture-08-overview.md)
- Notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/notes [raw](../../raw/lectures/lecture-08-notes.md)
- Whiteboard, twenty scenes: https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/whiteboard [raw](../../raw/lectures/lecture-08-whiteboard.md)
- No-code notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/notes-no-code [raw](../../raw/lectures/lecture-08-notes-no-code.md#from-localhost-to-a-live-link)

See also: [No-code](lecture-08-no-code.md), [Race condition](../concepts/race-condition.md), [PostgreSQL](../concepts/postgresql.md), [RLS](../concepts/rls.md), [ER diagram](../concepts/er-diagram.md), [localhost](../concepts/localhost.md), [Supabase tables](../how-to/create-a-supabase-project-and-tables.md)
