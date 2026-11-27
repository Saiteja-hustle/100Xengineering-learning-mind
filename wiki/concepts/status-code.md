---
title: Status code
summary: The three digits on every reply (2xx worked, 4xx yours, 5xx theirs) and which part of a request each code points to. Lecture 4.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Status code

A status code is the three digits on the reply. 2xx worked, 4xx yours, 5xx theirs. [Lecture 4 notes, 07](../../raw/lectures/lecture-04-notes.md#07-words-you-met)

## How Lecture 4 got there

- In Lecture 2 the machine stayed silent; in Round Three it answered every message with a number and at most five words, so every failure carried information. [Lecture 4 notes, 02](../../raw/lectures/lecture-04-notes.md#02-round-three-the-machine-that-answers-in-codes)
- The codes in the game were 429, 404, 400, 405, 401 and 201, and on the web they are called the status code. [Lecture 4 notes, 03](../../raw/lectures/lecture-04-notes.md#03-the-six-parts-named)

## Which part each code points to

- 404 points at the address, 405 at the action, 401 at the key, 400 at the package, and 429 means too many requests. [Troubleshooting](../../raw/lectures/lecture-04-troubleshooting.md)
- A 5xx is their machine, not yours; `/aarav/broken` returns a 500 on purpose for practice. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- 201 means something new was created, such as your key at Aarav's. [Request Builder, 04](../../raw/lectures/lecture-04-request-builder.md#04-round-three-for-real)
- Aarav's machine checks the parts in order: address, then action, then key, then package; the first part that fails is the only error you get. [Lecture 4 kit, 3](../../raw/lectures/lecture-04-kit.md#3-aaravs-doors)

## What it is used for

- Reading a failure: the code names the part of your request to look at. [Troubleshooting](../../raw/lectures/lecture-04-troubleshooting.md)
- The practice set's break-it table: for 400, 401, 404, 405 and the 500, what you changed, the code you got, and the part it points to. [Practice set, 01](../../raw/practice/lecture-04-practice-set.md#01-what-to-submit-0-of-5-ready)
- In your own API design, each reply lists the success code and at least one failure code. [Practice set, 04](../../raw/practice/lecture-04-practice-set.md#04-deliverable-5-design-your-api)

## Common mistake

- A 200 means your request was fine, not that you got what you wanted: a READ before any diagnosis existed came back 200 with an empty list. [Lecture 4 notes, 02](../../raw/lectures/lecture-04-notes.md#02-round-three-the-machine-that-answers-in-codes)
- A CORS block has no status code, because no request reached the machine. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)

See also: [Lecture 4](../lectures/lecture-04.md), [Fix a failed request](../how-to/fix-a-failed-request.md), [Request](request.md)
