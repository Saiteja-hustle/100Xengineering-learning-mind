---
title: localhost
summary: localhost (127.0.0.1) means this machine; a link to it works only on yours, so never share one. Lecture 8.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# localhost

localhost is `127.0.0.1`: this machine. A link to it works only on yours. [Lecture 8 notes](../../raw/lectures/lecture-08-notes.md#13-next-the-hackathon)

## Where it came from

- Lecture 8 kept two environments apart: local is everything running on your laptop, production is the link a real user opens. [Lecture 8 notes, 02](../../raw/lectures/lecture-08-notes.md#02-local-first-then-production)
- Running `uvicorn api.index:app --reload` serves the API at `127.0.0.1:8000`. [Lecture 8 whiteboard, 02](../../raw/lectures/lecture-08-whiteboard.md#local-first-then-production-only-the-address-changes)
- Gradio then posts to `http://127.0.0.1:8000/api/diagnose`, with no key in the file. [Lecture 8 notes, 02](../../raw/lectures/lecture-08-notes.md#02-local-first-then-production)

## What it is for

- Test a change on your laptop first, so Aarav does not pay for your test. [Lecture 8 notes, 02](../../raw/lectures/lecture-08-notes.md#02-local-first-then-production)
- Go to production by changing one thing, the address: swap the local URL for your `vercel.app` URL. [Lecture 8 notes, 02](../../raw/lectures/lecture-08-notes.md#02-local-first-then-production)

## Common mistake

- Sending a `127.0.0.1` link. It opens on yours and nobody else's; anything you submit or share has to be a deployed link. [Lecture 8 notes, 02](../../raw/lectures/lecture-08-notes.md#02-local-first-then-production)

See also: [Lecture 8](../lectures/lecture-08.md)
