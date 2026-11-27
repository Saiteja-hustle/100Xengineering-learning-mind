---
title: RLS (row level security)
summary: Row level security: a policy in SQL on which rows each user can read or write, checked against auth.uid(). Lecture 8.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# RLS (row level security)

RLS is row level security: a policy on which rows each user can read or write. [Lecture 8 notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)

## How Lecture 8 got there

- Types are enforced by the database already. Who can read which row is not. [Lecture 8 notes, 11](../../raw/lectures/lecture-08-notes.md#11-whose-row-is-this)
- Mira joins. If she finds the URL and a key, one `select *` returns Aarav's workflows too. [Lecture 8 notes, 11](../../raw/lectures/lecture-08-notes.md#11-whose-row-is-this)
- The policy, written in SQL: you see only the rows where `auth.uid()` matches the row's owner. [Lecture 8 notes, 11](../../raw/lectures/lecture-08-notes.md#11-whose-row-is-this)
- Pydantic was policy plus enforcement for the API. RLS is the same for rows. [Lecture 8 whiteboard, 19](../../raw/lectures/lecture-08-whiteboard.md#whose-row-is-this)

## What it needs

- Login: in Supabase's Authentication tab, start with the email provider. Google, Apple and the rest come with third-party costs. [Lecture 8 notes, 11](../../raw/lectures/lecture-08-notes.md#11-whose-row-is-this)
- Each signed-up user gets a UID in a separate auth table, and RLS checks it. [Lecture 8 notes, 11](../../raw/lectures/lecture-08-notes.md#11-whose-row-is-this)
- The publishable key is safe in a browser only once row level security is on. [Lecture 8 notes, 08](../../raw/lectures/lecture-08-notes.md#08-the-same-four-dials)

## Common questions

- Access or injection? Both: an injected query without a matching UID gets nothing. [Lecture 8 notes, 12](../../raw/lectures/lecture-08-notes.md#12-from-the-chat)
- It is advanced for now: store first, then RLS for logged-in users, then deeper auth. [Lecture 8 notes, 11](../../raw/lectures/lecture-08-notes.md#11-whose-row-is-this)

See also: [Lecture 8](../lectures/lecture-08.md), [PostgreSQL](postgresql.md)
