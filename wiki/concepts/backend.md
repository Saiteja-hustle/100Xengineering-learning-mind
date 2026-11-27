---
title: Backend
summary: The machine between your UI and everything else; it holds keys and stores data. Why the key cannot live in the page. Lecture 4, built in Lecture 5.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Backend

The backend is the machine between your UI and everything else. It holds keys and stores data. [Lecture 4 notes, 07](../../raw/lectures/lecture-04-notes.md#07-words-you-met)

## How Lecture 4 got there

- In step 9 of the Request Builder you see your Groq key in plain text in DevTools. If Aarav's product worked like this, every visitor could read his key and spend his money. [Request Builder, 09](../../raw/lectures/lecture-04-request-builder.md#09-find-your-key-and-where-it-should-live)
- In step 5, a Read of diagnoses you had just created came back 200 and an empty list, because that machine has no database. [Request Builder, 05](../../raw/lectures/lecture-04-request-builder.md#then-read-what-you-created)

## The three boxes

- UI, then backend, then Groq: the UI calls only the backend, and the backend holds the Groq key and stores the data, because a page can do neither. [Practice set, 04](../../raw/practice/lecture-04-practice-set.md#04-deliverable-5-design-your-api)
- The backend keeps the Groq key in an environment variable, so the visitor's browser never sees it. [Keys, 02](../../raw/lectures/lecture-04-key-safety.md#02-where-a-key-lives)
- Backends are not subject to CORS, which is one more reason the call to Groq moves to a backend. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)

## What it is used for

- Building that backend is the Lecture 5 practical, for both tracks: code track in Python, no-code track in Antigravity. [Lecture 4 notes, Dates](../../raw/lectures/lecture-04-notes.md#dates)
- Code track: the step 8 Python file becomes the body of your FastAPI route in Lecture 5. [Request Builder, 08](../../raw/lectures/lecture-04-request-builder.md#08-put-a-model-behind-it)
- Where the data should live is Lecture 6. [Request Builder, 05](../../raw/lectures/lecture-04-request-builder.md#then-read-what-you-created)

## Common mistake

- In Antigravity, if a step in the agent's plan puts the Groq key in the page, reject that step. [Lecture 4 kit, 5](../../raw/lectures/lecture-04-kit.md#no-code-track-the-four-boxes)
- In your API design, no key sits in the UI box. [Practice set, 04](../../raw/practice/lecture-04-practice-set.md#04-deliverable-5-design-your-api)

See also: [Lecture 4](../lectures/lecture-04.md), [Keep your Groq key safe](../how-to/keep-your-groq-key-safe.md)
