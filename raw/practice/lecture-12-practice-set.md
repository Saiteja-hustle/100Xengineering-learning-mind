---
title: Practice Set 3: Write the Code Behind the Bench
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-12-building-with-tool-calling-and-mcp/practice-set
file: c8/module-2/lecture-12-building-with-tool-calling-and-mcp/practice-set.html
lecture: 12
about: Practice set 3 · after Lecture 12 · Code track
taken: 2026-11-27
site_commit: 4fd0f0d
words: 304
---

# Write the code behind the bench

Due before Lecture 13, Fri 20 Nov 2026.

The brief

On the [Tool Bench](https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/bench) you pressed buttons. Now write the code behind each one, on the same course sheet, then put the tool on the internet. Every step is in [the c8-tools repo](https://github.com/Siddhant-Goswami/c8-tools#readme).

## 01 What you write

| On the bench | In the repo |   |
| --- | --- | --- |
| The sheet | `get_lecture(number)` | Given |
| The model | `ask_model(messages, tools)` | Given |
| Your server | The bottom of `tool_call.py` | Part 1 |
| The sheet's server | `mcp_server.py` | Part 2 |

[Set up](https://github.com/Siddhant-Goswami/c8-tools#setup) first: fork the repo, install, add your Groq key.

## 02 Part 1: the tool call

In `tool_call.py`. Run it after every step.

1. [Ask without a card](https://github.com/Siddhant-Goswami/c8-tools#step-1-ask-without-a-card)
2. [Write the card](https://github.com/Siddhant-Goswami/c8-tools#step-2-write-the-card)
3. [Run the request](https://github.com/Siddhant-Goswami/c8-tools#step-3-run-the-request)
4. [Hand the row back](https://github.com/Siddhant-Goswami/c8-tools#step-4-hand-the-row-back)
5. [Let your code carry it](https://github.com/Siddhant-Goswami/c8-tools#step-5-let-your-code-carry-it)
6. [Test the card](https://github.com/Siddhant-Goswami/c8-tools#step-6-test-the-card)

Done when the same file answers a lecture question from the sheet and "What is an API?" on its own.

## 03 Part 2: the MCP server

In `mcp_server.py`.

1. [Move the function](https://github.com/Siddhant-Goswami/c8-tools#step-1-move-the-function)
2. [Write the card into the function](https://github.com/Siddhant-Goswami/c8-tools#step-2-write-the-card-into-the-function)
3. [Switch it on](https://github.com/Siddhant-Goswami/c8-tools#step-3-switch-it-on)
4. [Put it on the internet](https://github.com/Siddhant-Goswami/c8-tools#step-4-put-it-on-the-internet)
5. [Call it from anywhere](https://github.com/Siddhant-Goswami/c8-tools#step-5-call-it-from-anywhere)

Done when `fastmcp call` returns the Lecture 12 row from your address on the internet.

## 04 Now your own data

[Do it once more](https://github.com/Siddhant-Goswami/c8-tools#now-your-own-data) with your own Google Sheet, a CSV file, a Supabase table, or an API from this course: your function, your card, your five questions.

## 05 Submit it

- The link to your fork, with the five-question table filled in.
- Your deployed address.

Once you're done, submit it on the LMS. We go through them in the office hour.
