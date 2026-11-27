---
title: Race condition
summary: Two writers at once, and one write is lost; why memory.txt breaks once several people write. Lecture 8.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Race condition

A race condition is two writers at once, and one write is lost. [Lecture 8 notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)

## How Lecture 8 got there

- Step 05 saved plans to `memory.txt`: read the whole file, add one line, write it all back, because `"w"` replaces the whole file. [Lecture 8 notes, 05](../../raw/lectures/lecture-08-notes.md#05-step-05--memorytxt-in-four-steps)
- Two learners posted at the same minute. Both requests got a 200, but the file held one plan. [Lecture 8 whiteboard, 07](../../raw/lectures/lecture-08-whiteboard.md#100-users-60000-lines-and-two-writers-at-once)
- Each request read the same old file and wrote its own version back, so whoever wrote last erased the other. [Lecture 8 whiteboard, 07](../../raw/lectures/lecture-08-whiteboard.md#100-users-60000-lines-and-two-writers-at-once)
- The server never lied. The file just cannot hold two writers. [Lecture 8 whiteboard, 07](../../raw/lectures/lecture-08-whiteboard.md#100-users-60000-lines-and-two-writers-at-once)

## What to do about it

- One user, under about ten operations a day, a fixed window: a file is fine. More than one user writing: think database. [Lecture 8 notes, 06](../../raw/lectures/lecture-08-notes.md#06-where-a-file-breaks-and-where-it-does-not)
- Read-only scales on a file: nobody writes, so nothing races. [Lecture 8 notes, 06](../../raw/lectures/lecture-08-notes.md#06-where-a-file-breaks-and-where-it-does-not)
- Writing is the expensive part. A database is a file system with fifty years of fixes. [Lecture 8 notes, 06](../../raw/lectures/lecture-08-notes.md#06-where-a-file-breaks-and-where-it-does-not)

## Common mistake

- Do not reach for a database by reflex; the need starts when your machine cannot keep up: many writers, 500s, lost lines. [Lecture 8 whiteboard, 08](../../raw/lectures/lecture-08-whiteboard.md#a-file-is-enough-until-people-write-at-once)

See also: [Lecture 8](../lectures/lecture-08.md), [PostgreSQL](postgresql.md)
