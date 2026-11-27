---
title: Endpoint
summary: The full address of one resource, path included; Lecture 5's Groq endpoint and why the domain alone fails.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Endpoint

An endpoint is "The full address of one resource, path included. The domain alone is not enough." [Lecture 5 notes, 17](../../raw/lectures/lecture-05-notes.md#17-words-you-met)

## Where it came from

- Lecture 5 asked "Where Is the URL?" while testing Groq in httpie.io/app. [Lecture 5 notes, 10](../../raw/lectures/lecture-05-notes.md#10-where-is-the-url-four-principles-in-the-code)
- `api.groq.com` on its own failed: DNS finds a server, it does not tell the server what you want. [Lecture 5 notes, 10](../../raw/lectures/lecture-05-notes.md#10-where-is-the-url-four-principles-in-the-code)
- The API reference gave the full endpoint: POST https://api.groq.com/openai/v1/chat/completions [Lecture 5 notes, 10](../../raw/lectures/lecture-05-notes.md#10-where-is-the-url-four-principles-in-the-code)

## What it is used for

- The address is the first of the four questions for any machine: "What is the address?" [Lecture 5 notes, 15](../../raw/lectures/lecture-05-notes.md#15-any-machine-four-lines)
- Swap the URL and key for OpenAI's and the same code runs. [Lecture 5 notes, 15](../../raw/lectures/lecture-05-notes.md#15-any-machine-four-lines)

## Common mistake

- A 404 can mean the wrong address: the domain alone, or a typo in the path. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)

See also: [Lecture 5](../lectures/lecture-05.md), [SDK](sdk.md)
