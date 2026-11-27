---
title: Where sources disagree: tools, names and numbers
summary: Course pages that disagree on deploy tools, Lecture 5's model, when tables reach Supabase, file counts, function names, bench size, coach time and Aarav's projects.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Where sources disagree: tools, names and numbers

None of these are dates or lecture titles, and all the pages were taken on the same day, so the rules in AGENTS.md say only that they disagree. Both versions are given. [Code sheet](../../raw/sheet/code-track.md)

## Tools

- Render: the code sheet lists "Python, FastAPI, Render" for Lecture 5 and "Gradio, FastAPI, Supabase, Render" for Lecture 8; its Lecture 7 row lists "FastAPI, Supabase". [Code sheet, Lecture 5](../../raw/sheet/code-track.md#fri-09-oct-2026--5-building-apis-and-backend), [Code sheet, Lecture 8](../../raw/sheet/code-track.md#sat-17-oct-2026--8-end-to-end-mvp-build-and-deploy)
- The Lecture 7 and 8 pages deploy to Vercel, not Render. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes), [Lecture 8 notes, 10](../../raw/lectures/lecture-08-notes.md#10-steps-07-and-08--the-server-remembers)
- The Lecture 4 overview lists Lecture 5's code track as "Python, requests, Gradio". [Lecture 4 overview](../../raw/lectures/lecture-04-overview.md#dates)

## Lecture 5's model

- The notes: "GPT OSS 120B, free at 30 requests per minute". [Lecture 5 notes, 04](../../raw/lectures/lecture-05-notes.md#04-filling-the-process-with-one-line)
- The troubleshooting page and the practice set use `openai/gpt-oss-20b`. [Lecture 5 troubleshooting](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect), [Lecture 5 practice set, 02](../../raw/practice/lecture-05-practice-set.md#02-the-five-steps-0-of-5-ready)
- Lecture 4's troubleshooting gives `openai/gpt-oss-120b`, "or `openai/gpt-oss-20b` as the fallback". [Lecture 4 troubleshooting](../../raw/lectures/lecture-04-troubleshooting.md)

## When the tables go into Supabase

- Lecture 6 notes: "Lecture 7, Fri 16 Oct. These tables go into Supabase". [Lecture 6 notes, 13](../../raw/lectures/lecture-06-notes.md#13-next-the-storage-box-gets-real)
- Lecture 6 overview and whiteboard: Lecture 8, Sat 17 Oct, "these exact tables, typed into Supabase". [Lecture 6 overview](../../raw/lectures/lecture-06-overview.md), [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#three-weeks-three-boxes)
- The code sheet's Lecture 7 row also says "Connect the backend to Supabase". [Code sheet, Lecture 7](../../raw/sheet/code-track.md#fri-16-oct-2026--7-connect-backend-to-database)
- What was taught: Lecture 7 notes move storage to Lecture 8, and Lecture 8 builds the tables. [Lecture 7 notes, 01](../../raw/lectures/lecture-07-notes.md#01-the-lecture-in-one-line), [Lecture 8 notes, 09](../../raw/lectures/lecture-08-notes.md#09-from-the-whiteboard-to-tables)

## Numbers and names

- gpt-oss-120b: "14 files, 65 GB" in the Lecture 6 notes' design sketch; "117 billion parameters in 15 files" on the whiteboard. [Lecture 6 notes, 07](../../raw/lectures/lecture-06-notes.md#07-the-high-level-design), [Lecture 6 whiteboard](../../raw/lectures/lecture-06-whiteboard.md#some-work-does-not-fit-in-that-box)
- Lecture 12: the notes build `get_lectures(track)`; Practice set 3 gives `get_lecture(number)`. Each is right for its own page. [Lecture 12 notes, 01](../../raw/lectures/lecture-12-notes.md#01-step-1-the-function), [Practice set 3, 01](../../raw/practice/lecture-12-practice-set.md#01-what-you-write)
- Lecture 13's Retrieval Bench: the overview says "Run all five questions"; the notes say "Do all seven stations." [Lecture 13 overview](../../raw/lectures/lecture-13-overview.md#try-it-yourself), [Lecture 13 notes, 09](../../raw/lectures/lecture-13-notes.md#09-now-do-the-retrieval-bench)

## The discovery-to-mvp-coach and Aarav

- Coach time: Assignment 1 says "Budget 60 to 90 minutes"; the workshop notes say 60 to 90 minutes in sections 07 and 14 but "The skill, 40 to 90 minutes" in section 13. [Assignment 1, 02](../../raw/practice/what-to-build-assignment-1.md#02-the-five-steps), [Workshop notes, 07](../../raw/practice/what-to-build-idea-to-app-notes.md#07-story-to-subject-to-evidence-to-causal-chain), [Workshop notes, 13](../../raw/practice/what-to-build-idea-to-app-notes.md#13-from-the-qa)
- The Aarav example says "About 90 to 150 minutes". [Aarav example, 01](../../raw/practice/what-to-build-aarav-example.md#01-how-the-coach-works)
- Aarav's projects: the workshop notes say 3 finished; the Aarav example says "3 half-finished projects". [Workshop notes, 06](../../raw/practice/what-to-build-idea-to-app-notes.md#06-aarav-at-1238-am-what-an-observation-looks-like), [Aarav example, 02](../../raw/practice/what-to-build-aarav-example.md#02-the-user-aarav)

See also: [Where sources disagree: status, titles and dates](where-sources-disagree.md), [From memory.txt to tables](from-memory-txt-to-tables.md), [Lecture 05](../lectures/lecture-05.md), [Lecture 06](../lectures/lecture-06.md), [Lecture 12](../lectures/lecture-12.md), [Lecture 13](../lectures/lecture-13.md)
