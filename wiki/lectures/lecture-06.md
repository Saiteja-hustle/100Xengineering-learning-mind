---
title: Lecture 6: Databases and domain modelling
summary: Lecture 6 (Sat 10 Oct, both tracks): Aarav's app forgets, memory.txt, storage on your server, the HLD, domain modelling, keys and pointers, Modelling Lab, practice set due Thu 15 Oct.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 6: Databases and domain modelling

Lecture 6, "Databases and domain modelling": Sat 10 Oct 2026, both tracks, combined theory. [No-code sheet](../../raw/sheet/no-code-track.md#sat-10-oct-2026--6-databases-and-domain-modelling), [code sheet](../../raw/sheet/code-track.md#sat-10-oct-2026--6-databases-and-domain-modelling)

Question: Aarav's app can think but cannot remember, so what is worth storing? [Overview](../../raw/lectures/lecture-06-overview.md)

## What happened, in order

- So far: UI to your server to the LLM on Groq's machine; each call needs "address, action, key, package". [Notes, 01](../../raw/lectures/lecture-06-notes.md#01-the-whiteboard-so-far)
- Outsource your thinking, not your understanding: a retired Llama 3 model in Groq's docs gives a 404. [Notes, 02](../../raw/lectures/lecture-06-notes.md#02-outsource-your-thinking-not-your-understanding)
- The LLM sits outside your server because of its size. [Notes, 03](../../raw/lectures/lecture-06-notes.md#03-where-should-each-piece-live)
- Aarav's app forgets: on Tuesday the call returns a 200, but the model has no idea which plan he means. Every request starts from nothing. [Notes, 04](../../raw/lectures/lecture-06-notes.md#04-aaravs-app-forgets)
- Memory dies when the app stops. Storage sits outside the app, on disk. [Whiteboard](../../raw/lectures/lecture-06-whiteboard.md#memory-dies-storage-survives)
- The fix, without saying "database": keep a `memory.txt`. After every reply, write down who said what, with the date and time. On the next request, send the file along with the prompt. [Notes, 05](../../raw/lectures/lecture-06-notes.md#05-derive-it-before-you-name-it)
- So `memory.txt` stores one shape: who, what, when. [Notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
- Start with the file and move up only when it breaks. [Notes, 05](../../raw/lectures/lecture-06-notes.md#05-derive-it-before-you-name-it)
- Storage and the key live on your server, because on the user's machine the user can wipe it and anyone can read it. [Notes, 06](../../raw/lectures/lecture-06-notes.md#06-where-does-storage-live)
- The high-level design of Aarav's app, with storage (7) as a file on your server. [Notes, 07](../../raw/lectures/lecture-06-notes.md#07-the-high-level-design)
- Worth storing is "the least you need to carry on next time": write the questions your app must answer tomorrow. [Notes, 08](../../raw/lectures/lecture-06-notes.md#08-what-is-worth-storing)
- Things become tables, facts become columns, links get a shape. [Notes, 09](../../raw/lectures/lecture-06-notes.md#09-three-questions-give-the-shape)
- Number rows with an `id` (the key); a link is a column on the many side; many-to-many needs a third table. [Notes, 10](../../raw/lectures/lecture-06-notes.md#10-keys-and-pointers)
- Two rules: "History is a row, not a cell." "Rows for facts, files for bytes." [Notes, 11](../../raw/lectures/lecture-06-notes.md#11-two-rules-that-save-you-later)
- Aarav's model: eight tables. [Notes, 12](../../raw/lectures/lecture-06-notes.md#12-aaravs-model)

## Numbers to remember

- GPT-OSS-120B needs about 65 GB of memory, plus GPUs; a 421-million-parameter model about 2.5 GB. [Notes, 03](../../raw/lectures/lecture-06-notes.md#03-where-should-each-piece-live)
- gpt-oss-120b: 117 billion parameters in 15 files; a laptop has 16 GB. [Whiteboard](../../raw/lectures/lecture-06-whiteboard.md#some-work-does-not-fit-in-that-box)
- A key sent to the browser let a stranger spend the $10 of credit. [Notes, 06](../../raw/lectures/lecture-06-notes.md#06-where-does-storage-live)
- The Modelling Lab is seven levels, about 2 hours. [Overview](../../raw/lectures/lecture-06-overview.md#your-path-this-week)

## Words it introduced

- Storage: "Anything that keeps things and gives them back". [Notes, 13](../../raw/lectures/lecture-06-notes.md#13-next-the-storage-box-gets-real)
- Timestamp: "The date and time saved with each entry". [Notes, 13](../../raw/lectures/lecture-06-notes.md#13-next-the-storage-box-gets-real)
- Client side: the user's machine. Server side: a machine you control. [Notes, 13](../../raw/lectures/lecture-06-notes.md#13-next-the-storage-box-gets-real)
- Thing (entity) gets a table; fact (attribute) gets a column; a block is a thing drawn in the lab. [Notes, 13](../../raw/lectures/lecture-06-notes.md#13-next-the-storage-box-gets-real)
- Shape: one-to-many, many-to-many or one-to-one; the many side holds the pointer. [Notes, 13](../../raw/lectures/lecture-06-notes.md#13-next-the-storage-box-gets-real)
- File storage: "Where bytes live. The row keeps the link." [Notes, 13](../../raw/lectures/lecture-06-notes.md#13-next-the-storage-box-gets-real)

## After the lecture

- Draw your app's HLD, then fill its storage box in the Modelling Lab. [Practice set](../../raw/practice/lecture-06-practice-set.md)
- Post four things (your HLD, Aarav's model, the Arena at 6 / 6, your model) in the Discord assignments channel before Thu 15 Oct, 8:30 pm IST. [Practice set, 01](../../raw/practice/lecture-06-practice-set.md#01-what-to-submit-0-of-4-ready)

## Pages

- [Overview](../../raw/lectures/lecture-06-overview.md): path this week. [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/)
- [Notes](../../raw/lectures/lecture-06-notes.md): the lecture. [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes)
- [Whiteboard](../../raw/lectures/lecture-06-whiteboard.md): 24 scenes. [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/whiteboard)
- [Modelling Lab](../../raw/lectures/lecture-06-modelling-lab.md): seven levels. [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab)
- [Troubleshooting](../../raw/lectures/lecture-06-troubleshooting.md): each lab cross. [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/troubleshooting)
- [Practice set](../../raw/practice/lecture-06-practice-set.md): what to submit. [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/practice-set)
- [Office hour](../../raw/practice/lecture-06-office-hour.md): Thu 15 Oct 2026. [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/office-hour)

See also: [Domain model](../concepts/domain-model.md), [Storage](../concepts/storage.md), [High-level design](../concepts/high-level-design.md), [Key](../concepts/key.md), [Pointer](../concepts/pointer.md), [Decide what your app stores](../how-to/decide-what-your-app-stores.md), [Lecture 05](lecture-05.md), [Lecture 07](lecture-07.md)
