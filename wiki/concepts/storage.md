---
title: Storage
summary: Storage (Lecture 6): anything that keeps things and gives them back; memory.txt first, on your server, storing only what the app needs next time.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Storage

Storage is "Anything that keeps things and gives them back: a file, a sheet, a database." [Lecture 6 notes, 13](../../raw/lectures/lecture-06-notes.md#13-next-the-storage-box-gets-real)

## How Lecture 6 derived it

- Aarav's app forgets: on Tuesday the model has no idea which plan he means. Every request starts from nothing. [Lecture 6 notes, 04](../../raw/lectures/lecture-06-notes.md#04-aaravs-app-forgets)
- Memory dies when the app stops. Storage sits outside the app, on disk, and keeps things after the app is gone. [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#memory-dies-storage-survives)
- The class solved it without saying "database": keep a `memory.txt`, write down who said what with the date and time after every reply, and send the file with the next prompt. [Lecture 6 notes, 05](../../raw/lectures/lecture-06-notes.md#05-derive-it-before-you-name-it)
- Claude Code remembers a project through one file, CLAUDE.md. [Lecture 6 notes, 05](../../raw/lectures/lecture-06-notes.md#05-derive-it-before-you-name-it)
- Storage with a shape, eight tables and their pointers kept outside the app, is a database. [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#storage-with-a-shape-has-a-name)

## Where it lives

- On your server, not the user's machine: the user can wipe it and anyone can read it. [Lecture 6 notes, 06](../../raw/lectures/lecture-06-notes.md#06-where-does-storage-live)
- The server reaches the file through the file system (read, write, edit), and that is an interface too. [Lecture 6 notes, 06](../../raw/lectures/lecture-06-notes.md#06-where-does-storage-live)

## What goes in it

- "the least you need to carry on next time". Write the questions your app must answer tomorrow; whatever they need is worth storing. [Lecture 6 notes, 08](../../raw/lectures/lecture-06-notes.md#08-what-is-worth-storing)
- Store too much and you pay for it, or get sued for it. Store too little and the app forgets. [Lecture 6 notes, 08](../../raw/lectures/lecture-06-notes.md#08-what-is-worth-storing)
- Bytes such as a screenshot go in file storage, and a row keeps the link. [Lecture 6 notes, 11](../../raw/lectures/lecture-06-notes.md#11-two-rules-that-save-you-later)

## Common mistake

- "Paying for a database to solve a file-sized problem is the expensive kind of wrong." Start with the file and move up only when it breaks. [Lecture 6 notes, 05](../../raw/lectures/lecture-06-notes.md#05-derive-it-before-you-name-it)

See also: [Lecture 6](../lectures/lecture-06.md), [Domain model](domain-model.md), [High-level design](high-level-design.md)
