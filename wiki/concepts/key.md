---
title: Key (primary key)
summary: Key (Lecture 6): the row's address, usually an id column, that never repeats; why a row's words cannot be its address.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Key (primary key)

A key is "The row's address, usually id. Never repeats." [Lecture 6 notes, 13](../../raw/lectures/lecture-06-notes.md#13-next-the-storage-box-gets-real)

## How Lecture 6 derived it

- Every row needs an address that never repeats. Its words cannot be it: two messages can both say "okay". So number the rows. [Lecture 6 notes, 10](../../raw/lectures/lecture-06-notes.md#10-keys-and-pointers)
- The number goes in a column called `id`, and that column is the row's key. [Lecture 6 notes, 10](../../raw/lectures/lecture-06-notes.md#10-keys-and-pointers)
- The whiteboard compares it to an apartment number. [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#every-row-needs-an-address)

## What it is for

- Other rows point at it: a pointer is a column holding another row's id. [Lecture 6 notes, 10](../../raw/lectures/lecture-06-notes.md#10-keys-and-pointers)

## Common mistake

- In the Modelling Lab, "… has no key" means no column is marked key. Add an `id` column and tick key. [Lecture 6 troubleshooting, 01](../../raw/lectures/lecture-06-troubleshooting.md#01-the-crosses-you-should-expect)

See also: [Pointer](pointer.md), [Domain model](domain-model.md), [Lecture 6](../lectures/lecture-06.md)
