---
title: Lecture 5: Building APIs and backend
summary: Lecture 5 (Fri 9 Oct 2026, code track): a raw requests.post to Groq replaces the echo chat; status codes, endpoint, free tier limits, practice set.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 5: Building APIs and backend

Lecture 5, "Building APIs and backend", was on Fri 09 Oct 2026. [Code track sheet](../../raw/sheet/code-track.md#fri-09-oct-2026--5-building-apis-and-backend)

The tracks differ: the code track sheet lists Python, FastAPI, Render; the no-code track sheet lists Antigravity. [Code track sheet](../../raw/sheet/code-track.md#fri-09-oct-2026--5-building-apis-and-backend), [No-code track sheet](../../raw/sheet/no-code-track.md#fri-09-oct-2026--5-building-apis-and-backend)

The notes, "APIs: Rip Off the Cushion", are for the code track: from an echo chat to a raw POST request that plans Aarav's week. [Lecture 5 notes](../../raw/lectures/lecture-05-notes.md#apis-rip-off-the-cushion)

## What happened, in order

- The Gradio chat from the last code lecture had input and output but no process in between. [Lecture 5 notes, 01](../../raw/lectures/lecture-05-notes.md#01-where-we-left-off-a-chat-that-repeats-you)
- A spec has three parts: the person, the golden dataset and the verifier. [Lecture 5 notes, 02](../../raw/lectures/lecture-05-notes.md#02-the-verifier-most-people-skipped)
- The task: fill the process with a Groq key and GPT OSS 120B, free at 30 requests per minute. [Lecture 5 notes, 04](../../raw/lectures/lecture-05-notes.md#04-filling-the-process-with-one-line)
- In four minutes, only one of the first three learner answers ran. [Lecture 5 notes, 05](../../raw/lectures/lecture-05-notes.md#05-four-minutes-and-what-the-machine-said)
- The code that ran gave a plan full of code, which Aarav cannot read: working is not the same as useful. [Lecture 5 notes, 06](../../raw/lectures/lecture-05-notes.md#06-working-is-not-the-same-as-useful)
- Groq's quickstart failed with Error 404 because the model `llama-3.3-70b-versatile` did not exist. [Lecture 5 notes, 08](../../raw/lectures/lecture-05-notes.md#08-go-to-the-source-and-read-the-404)
- The request was tested in httpie.io/app; `api.groq.com` alone failed until the full endpoint was used. [Lecture 5 notes, 10](../../raw/lectures/lecture-05-notes.md#10-where-is-the-url-four-principles-in-the-code)
- The content is a fixed instruction plus Aarav's changing workflow, judged against the golden pair. [Lecture 5 notes, 11](../../raw/lectures/lecture-05-notes.md#11-prompt--input--package)
- The SDK hides the URL and POST behind abstraction. [Lecture 5 notes, 12](../../raw/lectures/lecture-05-notes.md#12-the-cushion-what-a-library-hides)
- The same call was rebuilt with `requests.post`, the key read from the environment. [Lecture 5 notes, 13](../../raw/lectures/lecture-05-notes.md#13-ripping-off-the-cushion-requestspost)
- The plan drifted into jargon, so the prompt changed: no jargon, one step at a time, the minimum action needed now. [Lecture 5 notes, 14](../../raw/lectures/lecture-05-notes.md#14-reading-the-plan-as-aarav-would)
- The raw version is provider-agnostic: swap the URL and key for OpenAI's and the same code runs. [Lecture 5 notes, 15](../../raw/lectures/lecture-05-notes.md#15-any-machine-four-lines)

## Numbers to remember

- Groq free tier: 30 requests per minute, roughly 200,000 tokens and 1,000 requests a day. [Lecture 5 notes, 09](../../raw/lectures/lecture-05-notes.md#09-free-is-a-design-decision)
- Status codes: 2xx worked, 4xx your mistake, 5xx theirs. [Lecture 5 notes, 17](../../raw/lectures/lecture-05-notes.md#17-words-you-met)
- 429 means more than 30 requests in a minute on your Groq account. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
- Endpoint: `https://api.groq.com/openai/v1/chat/completions`. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)

## Words it introduced

- Process, golden dataset, verifier, deterministic system, endpoint, DNS, status code, abstraction, SDK, environment variable, rate limit, JQL. [Lecture 5 notes, 17](../../raw/lectures/lecture-05-notes.md#17-words-you-met)
- JQL: Jira Query Language, which the plan suggested for pulling Aarav's tickets. [Lecture 5 notes, 17](../../raw/lectures/lecture-05-notes.md#17-words-you-met)
- DNS: Domain Name System: finds which server a domain points to. [Lecture 5 notes, 17](../../raw/lectures/lecture-05-notes.md#17-words-you-met)

## After the lecture

- Submit Assignment 1: "The deadline was 9 October; the late window is open with a penalty." [Lecture 5 notes, 18](../../raw/lectures/lecture-05-notes.md#18-before-the-next-office-hour)
- The practice set: connect your Gradio app to an LLM with a raw `requests.post`, checked against your golden pair. [Practice set](../../raw/practice/lecture-05-practice-set.md#building-apis)
- Hand in six things: app screenshot, code file, raw request screenshot, prediction log, verification note, the 201 question. [Practice set, 01](../../raw/practice/lecture-05-practice-set.md#01-what-to-submit-0-of-6-ready)
- No Groq or OpenAI SDK in the final file. [Practice set, 02](../../raw/practice/lecture-05-practice-set.md#02-the-five-steps-0-of-5-ready)
- Post on the C8 Discord code channel; earliest posts are reviewed first. No due date is written. [Practice set, 09](../../raw/practice/lecture-05-practice-set.md#09-where-to-post-and-how-to-get-unblocked)

## Pages

- Overview ([page](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/)). [Overview](../../raw/lectures/lecture-05-overview.md)
- Notes ([page](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/notes)). [Lecture 5 notes](../../raw/lectures/lecture-05-notes.md)
- Troubleshooting: each error, its cause and fix ([page](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/troubleshooting)). [Troubleshooting](../../raw/lectures/lecture-05-troubleshooting.md)
- Practice set ([page](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/practice-set)). [Practice set](../../raw/practice/lecture-05-practice-set.md)
- No-code notes ([page](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/notes-no-code)). [No-code notes](../../raw/lectures/lecture-05-notes-no-code.md)

See also: [No-code track](lecture-05-no-code.md), [Endpoint](../concepts/endpoint.md), [Abstraction](../concepts/abstraction.md), [SDK](../concepts/sdk.md), [Environment variable](../concepts/environment-variable.md), [Rate limit](../concepts/rate-limit.md), [Fix a failed LLM API request](../how-to/fix-a-failed-llm-api-request.md), [Call an LLM with requests.post](../how-to/call-an-llm-with-requests-post.md)
