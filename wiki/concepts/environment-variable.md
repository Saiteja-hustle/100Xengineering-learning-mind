---
title: Environment variable
summary: Where API keys live, outside your code; Lecture 5's GROQ_API_KEY, how to set it, and the KeyError when it is missing.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Environment variable

An environment variable is "Where keys live, outside your code, so they never reach a screenshot." [Lecture 5 notes, 17](../../raw/lectures/lecture-05-notes.md#17-words-you-met)

## Where it came from

- In Lecture 5 the key for `requests.post` comes from your environment. [Lecture 5 notes, 13](../../raw/lectures/lecture-05-notes.md#13-ripping-off-the-cushion-requestspost)
- Set it with `export GROQ_API_KEY=...` in the terminal; it vanishes on restart. [Lecture 5 notes, 13](../../raw/lectures/lecture-05-notes.md#13-ripping-off-the-cushion-requestspost)
- On Windows PowerShell the practice set shows `$env:GROQ_API_KEY="gsk_your_key_here"`. [Practice set, step 4](../../raw/practice/lecture-05-practice-set.md#step-4--the-shape-of-the-change)

## Rules

- Keys never in code or screenshots: set it in the terminal, never in the file. [Practice set, 06](../../raw/practice/lecture-05-practice-set.md#06-rules-of-the-build)
- If a key leaks, revoke it and create a new one. [Practice set, 06](../../raw/practice/lecture-05-practice-set.md#06-rules-of-the-build)

## Common mistake

- `KeyError: 'GROQ_API_KEY'`: the variable is not set in this terminal. Set it again before `python app.py`. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)
- A 401 can mean the variable is not set in the same terminal that runs the app. [Troubleshooting, 01](../../raw/lectures/lecture-05-troubleshooting.md#01-the-errors-you-should-expect)

See also: [Lecture 5](../lectures/lecture-05.md), [Fix a failed LLM API request](../how-to/fix-a-failed-llm-api-request.md)
