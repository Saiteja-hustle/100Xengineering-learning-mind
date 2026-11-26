---
title: Lecture Notes: APIs, Rip Off the Cushion
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/notes
file: c8/module-2/lecture-05-building-apis/notes.html
lecture: 5
about: Lecture notes · Lecture 5 · Code track
taken: 2026-11-27
site_commit: 4fd0f0d
words: 1670
---

# APIs: Rip Off the Cushion

From an echo chat with no process to a raw POST request that plans Aarav's week. Read once end to end, then rebuild section 10 and section 13 on your own machine.

Fri 9 Oct 2026Instructor: Siddhant GoswamiCohort 8 · Module 2

## 01 Where We Left Off: A Chat That Repeats You

The Gradio app from the last code lecture: `message` is the input, the `return` line is the output, and there is nothing in between.

What you have to find is the **process**: the step that turns your user's input into an output they can use. You cannot write the process for a problem you have not done by hand.

## 02 The Verifier Most People Skipped

A spec has three parts: the **person**, the **golden dataset** (ideal input and ideal output, written after talking to real users) and the **verifier**, a written condition that tells you whether an output is good. If you cannot tell a good output from a bad one in your user's domain, do not build yet.

Adding two numbers, an exam result and a refund decision gave three families: verification by rule, by judgment, and unverifiable. A system that gives the same output for the same input every time is **deterministic**, and this part of Module 2 lives there.

## 03 Why Learn It When Agents Can Write It

**Thinking can be outsourced. Understanding cannot.** We are not learning code to write it faster by hand. We are learning how deterministic systems behave, because a system you do not understand is a system you cannot verify: an agent, a mobile app or legacy enterprise software.

## 04 Filling the Process With One Line

With the manual work for Aarav done, the process fits in one line of pseudocode:

The **prompt** is the valuable part: the instruction refined after talking to real Aaravs. The task was to make that line real with a Groq key ([console.groq.com/keys](https://console.groq.com/keys)) and GPT OSS 120B, free at 30 requests per minute.

## 05 Four Minutes, and What the Machine Said

| Deep | An OpenAI client pointed at the Groq address. Errors: missing API key, then `gr` not defined. Every error is a hint about what broke. |
| --- | --- |
| Anand | `LLM` was never defined, so the call could not run. |
| Bhavani | It ran: the only working answer of the first three. It also carried things nobody asked for and no prompt at all. |
| Abhinand | Cleanest: template kept, process filled. But the interface was swapped, names changed for no reason, and the prompt was the docs' default. |

## 06 Working Is Not the Same as Useful

Bhavani's code passed; the plan did not. It was full of code, and Aarav is a business analyst who cannot read Python yet. If the most complex technology on Earth does not deliver value to the end user, it was a waste of everyone's time.

## 07 The Minimum Path

Under time pressure with one clear instruction, nobody changes the interface or adds ten parameters. Extra, unrequested structure is the fingerprint of pasting the task into an AI without understanding. Ask first: what is the smallest change that makes this work?

## 08 Go to the Source, and Read the 404

Go to the official source before any AI. Groq's quickstart (`pip install groq`, export `GROQ_API_KEY`, a short script) failed as pasted:

**Error 404.** *The model `llama-3.3-70b-versatile` does not exist or you do not have access to it.*

404 is the client's mistake and means *not found*. Not found what? The message says: the model. Change the name to GPT OSS and run again. The status code tells you whose fault it is; the message tells you what.

## 09 Free Is a Design Decision

Groq's free tier: 30 requests per minute, roughly 200,000 tokens and 1,000 requests a day. With a per-user quota, that powers a real MVP for one or two users at zero cost.

## 10 Where Is the URL? Four Principles in the Code

Tested live in [httpie.io/app](https://httpie.io/app) (a browser address bar only sends GET). `api.groq.com` on its own failed: DNS finds a server, it does not tell the server what you want. The API reference gives the full endpoint:

POST https://api.groq.com/openai/v1/chat/completions

The whole Groq API, tested without writing code. You can do this in the browser right now.

## 11 Prompt + Input = Package

The message content became a plain instruction followed by Aarav's real workflow:

*"Here is the workflow of an analyst working at an IT company in India. Diagnose and generate a plan to automate this work, or a part of the work."* [Aarav's workflow pasted below]

Both share one `content` field, but the instruction is yours and stays the same; the workflow is his and changes every time. The loop: chat UI captures input, prompt plus input goes to the LLM API, JSON comes back, you extract `content`, Gradio renders it to Aarav. Judge it against the golden pair, not "looks good".

## 12 The Cushion: What a Library Hides

In the SDK code that worked, neither the URL nor POST is visible: both are hidden behind **abstraction**.

A passenger enjoys the comfort of a car. A driver understands its controls and knows what to do when things go wrong.

**Comfort without understanding comes at the cost of control.**

In software, SDKs, libraries, no-code/vibe-coding tools are like comfortable passenger seats. They make the journey easier by hiding the machinery underneath.

But hidden machinery doesn't disappear.

When something breaks, what you understand determines what you can fix.

**To drive software machines, understand its controls: APIs, endpoints, authentication, requests, and responses.**

**Use abstractions for comfort. Build understanding for control.**

## 13 Ripping Off the Cushion: requests.post

Same as the browser test, now in Python, with every principle visible:

- **The key** comes from your environment. Set it with `export GROQ_API_KEY=...` in the terminal; it vanishes on restart.
- **The content** is static prompt plus dynamic `message`. That one line in front of Aarav's text is the P in input, process, output.
- If `import requests` fails, run `pip install requests`.

## 14 Reading the Plan as Aarav Would

The plan used Aarav's real week: open Jira, read the tickets, write the status, post on Slack. Useful. Then it drifted into architecture, databases and languages: jargon. The verifier produced a prompt change: no jargon, one step at a time, the minimum action needed now. One JQL line on day one, Python on day two, the Jira API by week four.

## 15 Any Machine, Four Lines

The raw version is provider-agnostic: swap the URL and key for OpenAI's and the same code runs. No new package, no dependence on anyone's SDK.

**The four questions for any machine.** What is the address? What is the action? Do I need a key, and how do I get it? What package does it expect? Answer those and about four lines connect your app to any machine on the internet.

Practice targets: the [public-apis list](https://github.com/public-apis/public-apis).

## 16 From the Q&A

| Make my API run a shell script? | Bash and Python speak different languages. You need a common language and rules: an interface problem, the one this module keeps solving. Send your script for a specific answer. |
| --- | --- |
| The key showed in the network inspector | Covered when you build your own API. Security comes in levels, chosen by what is at stake: a to-do app and a Fortune 500 company do not need the same lock. |
| Host my own API locally? | A recorded video is coming. Watch it, then bring the question to office hours. |
| Feedback | Your best feedback comes from your own Aarav. Queries on Discord, not DMs; Monday and Tuesday are the reply slots. |

## 17 Words You Met

**Words from this lecture**

- **Process**: The step that turns input into output: your prompt plus the user's message, sent to an LLM.
- **Golden dataset**: Ideal input and output pairs, written from doing the job by hand.
- **Verifier**: A written condition that says whether an output is good enough for the user.
- **Deterministic system**: Same input, same output, every time. Verifiable by rule.
- **Endpoint**: The full address of one resource, path included. The domain alone is not enough.
- **DNS**: Domain Name System: finds which server a domain points to.
- **Status code**: The machine's verdict: 2xx worked, 4xx your mistake, 5xx theirs.
- **Abstraction**: Hiding detail so you work at a higher level. Comfort that costs understanding.
- **SDK**: A provider's code wrapped around address, action, key and package.
- **Environment variable**: Where keys live, outside your code, so they never reach a screenshot.
- **Rate limit**: Requests allowed per minute or day. Groq free: 30 per minute.
- **JQL**: Jira Query Language, which the plan suggested for pulling Aarav's tickets.

## 18 Before the Next Office Hour

1. **Submit Assignment 1** if you have not. The deadline was 9 October; the late window is open with a penalty.
2. **Run the raw request in [httpie.io/app](https://httpie.io/app).** POST, full endpoint, your key, a working model. Predict the status code first.
3. **Rebuild section 13** for your own observation (or Aarav's), with your prompt and your user's real input.
4. **Check one output against your golden pair** and write one prompt change the check forced.
5. **Post a screenshot** of the working app on the Discord code channel. Earliest posts are reviewed first.

Use abstractions for comfort. Build understanding for control.

Keep this

An LLM is not magic inside your app. It is a machine at an address, and you reach it like any API: an address, an action, a key and a package. The process is your prompt plus your user's input, sent to that address. None of it counts until your verifier says the output helps the person you built it for.
