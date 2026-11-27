---
title: Request and response
summary: An HTTP API request carries four things (address, action, key, package); the reply carries two (code, package). Derived in Lecture 4 Round Three.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Request and response

Every request between two machines carries four things: an address, an action, a key, and a package in a format both sides agree on. Every reply carries two: a code and a package. [Lecture 4 notes, 07](../../raw/lectures/lecture-04-notes.md#07-words-you-met)

## How Lecture 4 got there

- Nobody listed these parts before Round Three; the machine's replies did, one at a time. [Lecture 4 notes, 02](../../raw/lectures/lecture-04-notes.md#02-round-three-the-machine-that-answers-in-codes)
- Everything on that envelope together is an HTTP API request. [Lecture 4 notes, 03](../../raw/lectures/lecture-04-notes.md#03-the-six-parts-named)

## The parts and their web names

- Address: the URL, or endpoint. The domain names the machine; the path names the door. [Lecture 4 notes, 03](../../raw/lectures/lecture-04-notes.md#03-the-six-parts-named)
- Action: the method, POST, GET, PUT or PATCH, DELETE. [Lecture 4 notes, 03](../../raw/lectures/lecture-04-notes.md#03-the-six-parts-named)
- Key: a header, `Authorization: Bearer <key>`; Bearer means whoever bears this key is let in. [Lecture 4 notes, 03](../../raw/lectures/lecture-04-notes.md#03-the-six-parts-named)
- Package: the body, written in JSON. [Lecture 4 notes, 03](../../raw/lectures/lecture-04-notes.md#03-the-six-parts-named)
- Code: the status code. Package back: the response body. [Lecture 4 notes, 03](../../raw/lectures/lecture-04-notes.md#03-the-six-parts-named)
- A header is a line written on the envelope, read without opening the letter. [Lecture 4 notes, 07](../../raw/lectures/lecture-04-notes.md#07-words-you-met)

## Why these parts exist

- Each part is there because an earlier system failed: TCP/IP gave the address, HTTP gave the action, the key and the code, REST gave nouns and CRUD, and JSON gave the package. [Lecture 4 notes, 06](../../raw/lectures/lecture-04-notes.md#06-optional-deep-dive-why-these-six-parts)
- HTTPS is HTTP in a sealed envelope, so nobody on the way can read your key; that was the DM in Round Three. [The Wire, rung 4](../../raw/lectures/lecture-04-the-wire.md#rung-4-delivered-but-what-do-you-want)

## What it is used for

- Input, Process, Output: the request is the input, the machine at the other end is the process, the reply is the output. [Lecture 4 notes, 03](../../raw/lectures/lecture-04-notes.md#03-the-six-parts-named)
- No-code tools ask for the same boxes: URL, Method, a header named Authorization, and a JSON body. [Practice set, 03](../../raw/practice/lecture-04-practice-set.md#03-code-track-and-no-code-track)

## Common mistake

- A Read sends no package. [Request Builder, 02](../../raw/lectures/lecture-04-request-builder.md#02-read-your-first-request)
- An address cannot hold a space, so it becomes `%20`; a raw space in an address is a classic 400. [Request Builder, 02](../../raw/lectures/lecture-04-request-builder.md#02-read-your-first-request)
- Keys go on the envelope, never in the address: anyone can read an address. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)

See also: [Lecture 4](../lectures/lecture-04.md), [CRUD](crud.md), [Status code](status-code.md), [JSON](json.md)
