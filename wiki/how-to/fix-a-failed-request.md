---
title: Fix a failed request
summary: Read the status code to find the broken part (404, 405, 401, 400, 429, 5xx, CORS), fix one part at a time, and ask for help. Lecture 4.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Fix a failed request

A failed request comes back with a code, and the code names the part of your request to look at. [Troubleshooting](../../raw/lectures/lecture-04-troubleshooting.md)

## Steps

1. If nothing gets through, paste `https://httpbin.org/get?text=hello` into the address bar. JSON back means your connection is fine; if that fails too, it is your network. [Troubleshooting, 01](../../raw/lectures/lecture-04-troubleshooting.md#01-first-rule-out-the-network)
2. Read the code: 404 address, 405 action, 401 key, 400 package, 429 too many requests, 5xx their machine. [Troubleshooting](../../raw/lectures/lecture-04-troubleshooting.md)
3. Change one part at a time, so you know which change fixed it. [Troubleshooting](../../raw/lectures/lecture-04-troubleshooting.md)
4. Still stuck after 20 minutes? Post the error in the help template. [Troubleshooting, 04](../../raw/lectures/lecture-04-troubleshooting.md#where-are-you)

## By code

- 401 from Groq: paste the key again with nothing around it; the header must read `Authorization: Bearer gsk_…`, one space after Bearer. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- 401 from Aarav: create a key with `POST https://100x-curriculum.vercel.app/aarav/keys` and send it as `Authorization: Bearer aarav_…`. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- 400: add `Content-Type: application/json`, fix the JSON, or name the field exactly `workflow`. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- 404 model does not exist: use `openai/gpt-oss-120b`, or `openai/gpt-oss-20b` as the fallback. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- 404 Not found: read the doors listed in the reply and copy one; `GET https://100x-curriculum.vercel.app/aarav` lists them all. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- 405: check the reply's `Allow` header and pick one of those methods. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- 429: wait the seconds in `retry-after`; use your own account, since more keys on one account do not help. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- Blocked by CORS or Failed to fetch: check the address, open the Console tab, try the request in the Builder or with curl. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- Groq reply looks empty: read `choices[0].message.content` and ignore `reasoning`; if `finish_reason` is `length`, remove a small `max_tokens`. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- 500: nothing in your request to fix; wait and try again. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)

## The help post

- Three parts, in order: status code and error (exact text), what I tried, and the request with the key masked. [Troubleshooting, 03](../../raw/lectures/lecture-04-troubleshooting.md#03-the-help-post)
- Helpers need the code and the error. They never need your key. [Troubleshooting, 03](../../raw/lectures/lecture-04-troubleshooting.md#03-the-help-post)

See also: [Status code](../concepts/status-code.md), [JSON](../concepts/json.md), [Keep your Groq key safe](keep-your-groq-key-safe.md), [Lecture 4](../lectures/lecture-04.md)
