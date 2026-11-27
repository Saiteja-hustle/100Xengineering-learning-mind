---
title: High-level design (HLD)
summary: High-level design (Lecture 6): the whiteboard of every box, whose machine it lives on, and the API calls between them; Aarav's HLD and the practice set.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# High-level design (HLD)

The high-level design is "The whiteboard: every box, where it lives, and the calls between them." [Lecture 6 notes, 13](../../raw/lectures/lecture-06-notes.md#13-next-the-storage-box-gets-real)

## How Lecture 6 got there

- The whiteboard is what interviewers, clients and investors ask you to draw: where does each piece live, and why? [Lecture 6 notes, 02](../../raw/lectures/lecture-06-notes.md#02-outsource-your-thinking-not-your-understanding)
- For every piece it answers three things: what it is, whose machine it lives on, and how it talks to the others. [Lecture 6 notes, 07](../../raw/lectures/lecture-06-notes.md#07-the-high-level-design)

## Aarav's HLD

- Aarav's machine: laptop (1), Chrome (2), UI (3). Your server (4) with POST /diagnose (5), the Groq key and storage (7), a file, memory.txt. Groq's machine: POST /chat/completions (6) and gpt-oss-120b. [Lecture 6 notes, 07](../../raw/lectures/lecture-06-notes.md#07-the-high-level-design)
- Numbers name the pieces, so you can say "5 calls 6". Arrows are API calls: address, action, key, package. [Lecture 6 notes, 07](../../raw/lectures/lecture-06-notes.md#07-the-high-level-design)

## Deciding where a piece lives

- Size: the LLM needs more memory than your server or Aarav's laptop has. [Lecture 6 notes, 03](../../raw/lectures/lecture-06-notes.md#03-where-should-each-piece-live)
- Privacy and security decide too: keys and stored data live on your server. [Lecture 6 notes, 06](../../raw/lectures/lecture-06-notes.md#06-where-does-storage-live)

## Drawing yours

- The practice set asks for your app's HLD: the user, an icon and a number per piece, a dashed zone per machine, every arrow an API call, and storage as a file on your server. [Lecture 6 practice set, 02](../../raw/practice/lecture-06-practice-set.md#02-draw-yours)

See also: [Lecture 6](../lectures/lecture-06.md), [Storage](storage.md), [API](api.md)
