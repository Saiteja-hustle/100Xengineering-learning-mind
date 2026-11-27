---
title: Lecture 7: Connect backend to database
summary: Lecture 7 (Fri 16 Oct 2026, code track): the Groq key leaves the browser; one function behind FastAPI and Pydantic, deployed to Vercel; practice set due Sat 17 Oct.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 7: Connect backend to database

Lecture 7 ran on Fri 16 Oct 2026, titled "Connect backend to database" on the sheet. [sheet](../../raw/sheet/code-track.md#fri-16-oct-2026--7-connect-backend-to-database)

- The two tracks had separate practicals: code track tools were FastAPI and Supabase, no-code track tools were Antigravity and Supabase. [sheet](../../raw/sheet/code-track.md#fri-16-oct-2026--7-connect-backend-to-database) [no-code sheet](../../raw/sheet/no-code-track.md#fri-16-oct-2026--7-connect-backend-to-database)
- These notes are code track, instructor Siddhant Goswami. [Notes](../../raw/lectures/lecture-07-notes.md#the-key-leaves-the-browser)
- The question: the key in Aarav's browser can be taken, so where should the Groq call live? [notes 05](../../raw/lectures/lecture-07-notes.md#05-step-01--the-leak)
- The answer: "The key lives on the machine that spends the money." [Overview](../../raw/lectures/lecture-07-overview.md#connect-backend-to-the-database)
- Storage moved to Lecture 8. [notes 01](../../raw/lectures/lecture-07-notes.md#01-the-lecture-in-one-line)

## What happened, in order

- Five things before you build: Python, an IDE, one LLM desktop app, GitHub, Vercel. [notes 02](../../raw/lectures/lecture-07-notes.md#02-five-things-before-you-build)
- Rent the machine: your laptop is a personal computer, your own server is an independent house, Vercel is the Airbnb. [notes 03](../../raw/lectures/lecture-07-notes.md#03-rent-the-machine)
- Pick one LLM desktop app: Codex, Claude Code, Hermes agent or OpenCode. [notes 04](../../raw/lectures/lecture-07-notes.md#04-pick-one-llm-desktop-app)
- Step 01, the leak: no key gives 401; a pasted key is readable in the Network tab. [notes 05](../../raw/lectures/lecture-07-notes.md#05-step-01--the-leak)
- Step 02, strip to the function: `diagnose(workflow)` takes text, returns a plan. It broke live on a retired model name. [notes 06](../../raw/lectures/lecture-07-notes.md#06-step-02--strip-it-to-the-function)
- Step 03: a FastAPI route `/api/diagnose`, action POST, Pydantic model `WorkflowIn` at the door. [notes 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- Deploy to Vercel: 404 wrong address, 500 key not on that machine, 200 with a plan is done. [notes 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
- Step 04: Gradio becomes a client with no key. [notes 09](../../raw/lectures/lecture-07-notes.md#09-step-04--gradio-becomes-a-client-tonight)
- From the chat: send JSON, convert on the user's device; you can mock the LLM. [notes 10](../../raw/lectures/lecture-07-notes.md#10-from-the-chat)

## What happens to memory.txt once deployed

- After step 04 the server "forgets every plan the moment it answers." [notes 09](../../raw/lectures/lecture-07-notes.md#09-step-04--gradio-becomes-a-client-tonight)
- Plans saved to `memory.txt` work locally and fail on Vercel: "The file dies." Lecture 8 fixes it with Supabase. [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)

## Numbers to remember

- Vercel hobby plan is free; a paid app is about $20 a month. [notes 03](../../raw/lectures/lecture-07-notes.md#03-rent-the-machine)
- FastAPI turns a function into an endpoint in four lines. [notes 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- Five years ago this was five people. [notes 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)

## Words it introduced

- repository: "A project on GitHub. All its files, and every save you made." [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)
- commit: "A save of your progress with a one-line reason. Local until you push." [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)
- push: "Send your commits from the laptop to the repository on the internet." [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)
- deploy: "Put your code on a rented machine with a URL." [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)
- environment variable: "Where keys live." [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)
- endpoint: one address with one action. [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)
- FastAPI: turns a function into an endpoint. [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)
- Pydantic: "The traffic police for everything that arrives." [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)
- business logic: "The one function that takes the input and makes the output." [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)
- CLI: command line interface. [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)

## After the lecture

- Practice set: steps 01 to 04 for your own app. [Practice set](../../raw/practice/lecture-07-practice-set.md#your-function-live-on-a-url)
- Due "before Lecture 8, Sat 17 Oct, 6 pm IST", posted in the Discord code channel. [Practice set](../../raw/practice/lecture-07-practice-set.md#your-function-live-on-a-url)
- Submit five: your function, a `/docs` screenshot, live URL with a 200, Gradio on the live URL, your error log. [set 01](../../raw/practice/lecture-07-practice-set.md#01-what-to-submit-0-of-5-ready)
- Bring to Lecture 8: your live URL and your Modelling Lab tables. [notes 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)

## Pages

- Overview: https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/ [Overview](../../raw/lectures/lecture-07-overview.md)
- Notes with sketches: https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/notes [Notes](../../raw/lectures/lecture-07-notes.md)
- Practice set: https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/practice-set [Practice set](../../raw/practice/lecture-07-practice-set.md)
- No-code notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/notes-no-code [source](../../raw/lectures/lecture-07-notes-no-code.md)

See also: [No-code track](lecture-07-no-code.md), [Lecture 6](lecture-06.md), [Lecture 8](lecture-08.md), [FastAPI](../concepts/fastapi.md), [Pydantic](../concepts/pydantic.md), [Deploy a FastAPI app to Vercel](../how-to/deploy-a-fastapi-app-to-vercel.md)
