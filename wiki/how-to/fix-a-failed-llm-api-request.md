---
title: Fix a failed LLM API request
summary: Read the status code and message, find the part that broke, apply the fix; Groq errors 401, 404, 400, 429, 5xx (Lecture 5).
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Fix a failed LLM API request

The status code says whose fault it is; the message says what. [Lecture 5 notes, 08](../../raw/lectures/lecture-05-notes.md#08-go-to-the-source-and-read-the-404)

## Steps

1. Print `r.status_code` and `r.json()` first. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
2. Read the code: 2xx worked, 4xx your mistake, 5xx theirs. [Lecture 5 notes, 17](../../raw/lectures/lecture-05-notes.md#17-words-you-met)
3. 401: check the header is `Authorization: Bearer <key>` and the variable is set in the same terminal. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
4. 404 about the model: use `openai/gpt-oss-20b`. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
5. 404 about the address: use `https://api.groq.com/openai/v1/chat/completions`. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
6. 400: a missing field or the wrong shape for `messages`; compare your `json=` with the practice set. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
7. 429: wait a minute. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
8. 5xx: their machine, not yours. Try again later. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
9. Try the fix the error points to before pasting anything into an LLM. [Practice set, 06](../../raw/practice/lecture-05-practice-set.md#06-rules-of-the-build)
10. Still stuck: post the status code, the exact message and what you tried on the Discord code channel, key masked. [Troubleshooting, 02](../../raw/lectures/lecture-05-troubleshooting.md#02-still-stuck)

## Python errors

- `ModuleNotFoundError: No module named 'requests'`: run `pip install requests`. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
- `NameError: name 'gr' is not defined`: add `import gradio as gr` at the top. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
- `KeyError: 'choices'`: the request failed, so the reply has `error` instead of `choices`. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)

See also: [Lecture 5](../lectures/lecture-05.md), [Environment variable](../concepts/environment-variable.md), [Rate limit](../concepts/rate-limit.md)
