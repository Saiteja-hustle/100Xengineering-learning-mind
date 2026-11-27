---
title: Rate limit
summary: Requests allowed per minute or day; Groq free tier is 30 per minute, roughly 200,000 tokens and 1,000 requests a day (Lecture 5).
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Rate limit

A rate limit is "Requests allowed per minute or day. Groq free: 30 per minute." [Lecture 5 notes, 17](../../raw/lectures/lecture-05-notes.md#17-words-you-met)

## Where it came from

- Lecture 5 called it "Free Is a Design Decision". [Lecture 5 notes, 09](../../raw/lectures/lecture-05-notes.md#09-free-is-a-design-decision)
- Groq's free tier: 30 requests per minute, roughly 200,000 tokens and 1,000 requests a day. [Lecture 5 notes, 09](../../raw/lectures/lecture-05-notes.md#09-free-is-a-design-decision)

## What it is used for

- With a per-user quota, that powers a real MVP for one or two users at zero cost. [Lecture 5 notes, 09](../../raw/lectures/lecture-05-notes.md#09-free-is-a-design-decision)
- Stay inside the free tier: "You will not need more." [Practice set, 06](../../raw/practice/lecture-05-practice-set.md#06-rules-of-the-build)

## When you hit it

- 429 Too many requests: more than 30 requests in a minute on your Groq account. Wait a minute. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)

See also: [Lecture 5](../lectures/lecture-05.md)
