---
title: SDK
summary: A provider's code wrapped around address, action, key and package; Lecture 5 replaced the Groq SDK with a raw requests.post.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# SDK

An SDK is "A provider's code wrapped around address, action, key and package." [Lecture 5 notes, 17](../../raw/lectures/lecture-05-notes.md#17-words-you-met)

## Where it came from

- In Lecture 5, the SDK code that worked hid the URL and POST behind abstraction. [Lecture 5 notes, 12](../../raw/lectures/lecture-05-notes.md#12-the-cushion-what-a-library-hides)
- Groq's quickstart uses `pip install groq`, export `GROQ_API_KEY` and a short script. [Lecture 5 notes, 08](../../raw/lectures/lecture-05-notes.md#08-go-to-the-source-and-read-the-404)

## What to use instead, and why

- The raw `requests.post` version is provider-agnostic: no new package, no dependence on anyone's SDK. [Lecture 5 notes, 15](../../raw/lectures/lecture-05-notes.md#15-any-machine-four-lines)
- The practice set asks for no Groq or OpenAI SDK in the final file. [Practice set, 02](../../raw/practice/lecture-05-practice-set.md#02-the-five-steps-0-of-5-ready)

## Common mistake

- Groq's own quickstart failed as pasted with Error 404, because its model name did not exist. [Lecture 5 notes, 08](../../raw/lectures/lecture-05-notes.md#08-go-to-the-source-and-read-the-404)

See also: [Abstraction](abstraction.md), [Endpoint](endpoint.md), [Lecture 5](../lectures/lecture-05.md)
