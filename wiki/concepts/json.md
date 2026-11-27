---
title: JSON
summary: A text format, not a language, for the package in a request: keys and values in curly braces. Lecture 4, with the 400 errors it causes.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# JSON

JSON is a text format, not a language: keys and values in curly braces. [Lecture 4 notes, 07](../../raw/lectures/lecture-04-notes.md#07-words-you-met)

## How Lecture 4 got there

- In Round Three the workflow sent as a plain sentence came back "400 Can't read." with the hint to send `{"workflow": "..."}`. [Lecture 4 notes, 02](../../raw/lectures/lecture-04-notes.md#02-round-three-the-machine-that-answers-in-codes)
- The Wire asks why a Python program and a JavaScript program would both accept curly braces, and shows a made-up format nobody else can read. [The Wire, rung 6](../../raw/lectures/lecture-04-the-wire.md#rung-6-two-programs-one-package)
- JSON dates from 2001, Douglas Crockford. [The Wire, rung 6](../../raw/lectures/lecture-04-the-wire.md#rung-6-two-programs-one-package)

## What it is used for

- JSON is the common language for the package; HTTP is the protocol for everything around it. [Lecture 4 notes, 03](../../raw/lectures/lecture-04-notes.md#03-the-six-parts-named)
- Every programming language and every no-code tool reads it, which is why it became the web's default package format. [The Wire, rung 6](../../raw/lectures/lecture-04-the-wire.md#rung-6-two-programs-one-package)
- A package needs the header `Content-Type: application/json`, so the machine knows which format to read. [Request Builder, 03](../../raw/lectures/lecture-04-request-builder.md#03-create-send-a-package)
- In Python, `json=` turns the dictionary into JSON and adds the Content-Type header for you. [Request Builder, 03](../../raw/lectures/lecture-04-request-builder.md#03-create-send-a-package)

## Common mistakes

- A missing comma, a missing closing quote or brace, a comma after the last field, or curly smart quotes pasted from a document give a 400. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- Field names must match exactly, in lower case: `workflow`, not `text` or `Workflow`. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- A no-code HTTP step with body type Text, Raw or Form sends a string and gets a 400; set the body type to JSON. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)

See also: [Lecture 4](../lectures/lecture-04.md), [Request](request.md)
