---
title: Lecture 5, no-code track: Building APIs and backend
summary: Lecture 5, no-code track (Fri 9 Oct 2026): the Magic Mirror app moves from Google AI Studio into Antigravity; a map of the files, pseudocode, keys in .env, one click traced with Groq, Replicate left to wire.
updated: 2026-11-27
written_by: Claude (Fable 5.2)
approved_by: Siddhant, 2026-11-27
---

# Lecture 5, no-code track: Building APIs and backend

Lecture 5 for the no-code track, "Building APIs and backend", was on Fri 09 Oct 2026. Tool: Antigravity. [No-code track sheet](../../raw/sheet/no-code-track.md#fri-09-oct-2026--5-building-apis-and-backend)

The room moved the app into Antigravity, mapped its files, directed the code in plain English, and called two outside services. [Notes](../../raw/lectures/lecture-05-notes-no-code.md#open-the-project-read-before-you-approve)

## What happened, in order

- The Magic Mirror app (a customer uploads a photo, picks a hairstyle and sees the new look) was still a prototype, with no backend. [Notes 01](../../raw/lectures/lecture-05-notes-no-code.md#01-what-the-app-is-still-missing)
- In AI Studio click Code, Export, Export to Antigravity. If export still fails, go through GitHub: push, then clone. Only the direct export brings the chat. [Notes 02](../../raw/lectures/lecture-05-notes-no-code.md#02-move-the-project-into-antigravity)
- Ask for a map before you change anything. "A request that names the file does not" let the LLM guess. [Notes 03](../../raw/lectures/lecture-05-notes-no-code.md#03-ask-for-a-map-before-you-change-anything)
- Read the code as pseudocode: "Write everything in pseudocode, and explain in plain English in maximum one para." [Notes 04](../../raw/lectures/lecture-05-notes-no-code.md#04-read-the-code-as-plain-english)
- Antigravity plans a change first. Read the plan, predict, question, approve or reject, then test. [Notes 05](../../raw/lectures/lecture-05-notes-no-code.md#05-read-predict-question-then-approve)
- Three parts: the front end, the backend, the database. The user sees only the front end. "Never trust the browser with your secrets." [Notes 06](../../raw/lectures/lecture-05-notes-no-code.md#06-the-screen-the-worker-and-the-memory)
- The secret keys go in the .env file, which you never commit to Git, even to a private repository. [Notes 07](../../raw/lectures/lecture-05-notes-no-code.md#07-where-the-keys-go-and-five-rules)
- Trace one click on a hairstyle recommender that calls Groq: no key gives an error, a key gives a reply in JSON, a field left out gives a bad request that names it. [Notes 08](../../raw/lectures/lecture-05-notes-no-code.md#08-trace-one-click-with-groq)
- Replicate offers many image generators through one API. GPT Image takes your OpenAI key, the two images and a prompt. The wiring is yours. [Notes 09](../../raw/lectures/lecture-05-notes-no-code.md#09-an-image-api-left-for-you-to-wire)

## Numbers to remember

- Aim to know 60 to 70% of what sits where. [Notes 03](../../raw/lectures/lecture-05-notes-no-code.md#03-ask-for-a-map-before-you-change-anything)
- Five rules for the coding tool: small components, reusable functions, clear names, screens apart from logic, no repeats. [Notes 07](../../raw/lectures/lecture-05-notes-no-code.md#07-where-the-keys-go-and-five-rules)
- A Groq key is shown once, so save it. [Notes 08](../../raw/lectures/lecture-05-notes-no-code.md#08-trace-one-click-with-groq)
- Before you believe "complete", test failure, storage and impatience: a double click, or a 10 second wait. [Notes 09](../../raw/lectures/lecture-05-notes-no-code.md#09-an-image-api-left-for-you-to-wire)

## Words it introduced

- Prototype: "An app you can click through, with no backend underneath yet." [Notes 09](../../raw/lectures/lecture-05-notes-no-code.md#09-an-image-api-left-for-you-to-wire)
- IDE: the app where you open a project's files. [Notes 09](../../raw/lectures/lecture-05-notes-no-code.md#09-an-image-api-left-for-you-to-wire)
- Repository: "One project's files, kept on GitHub." [Notes 09](../../raw/lectures/lecture-05-notes-no-code.md#09-an-image-api-left-for-you-to-wire)
- Clone: "To download a copy of a repository." [Notes 09](../../raw/lectures/lecture-05-notes-no-code.md#09-an-image-api-left-for-you-to-wire)
- Pseudocode: "A program's logic in plain English, step by step. It does not run." [Notes 09](../../raw/lectures/lecture-05-notes-no-code.md#09-an-image-api-left-for-you-to-wire)
- Front end: the screens. [Notes 09](../../raw/lectures/lecture-05-notes-no-code.md#09-an-image-api-left-for-you-to-wire)
- Database: "The part of an app that remembers". [Notes 09](../../raw/lectures/lecture-05-notes-no-code.md#09-an-image-api-left-for-you-to-wire)
- .env: "The file that holds a project's secret keys. Never pushed to GitHub." [Notes 09](../../raw/lectures/lecture-05-notes-no-code.md#09-an-image-api-left-for-you-to-wire)

## After the lecture

- Your turn: sign up on Replicate and pick an image generator. [Notes 10](../../raw/lectures/lecture-05-notes-no-code.md#10-your-turn-wire-the-image-api)
- Before you prompt, write the flow in order: the input, the steps, the APIs, what is stored, the output. [Notes 10](../../raw/lectures/lecture-05-notes-no-code.md#10-your-turn-wire-the-image-api)
- Ask Antigravity to build it, and run the loop from section 05 on every change. [Notes 10](../../raw/lectures/lecture-05-notes-no-code.md#10-your-turn-wire-the-image-api)
- "List each place you get stuck, and bring the list to the office hour." [Notes 10](../../raw/lectures/lecture-05-notes-no-code.md#10-your-turn-wire-the-image-api)

## Pages

- No-code notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/notes-no-code [source](../../raw/lectures/lecture-05-notes-no-code.md)

See also: [Lecture 5, code track](lecture-05.md), [Lecture 3, no-code track](lecture-03-no-code.md), [Lecture 7, no-code track](lecture-07-no-code.md), [Backend](../concepts/backend.md), [API](../concepts/api.md), [Environment variable](../concepts/environment-variable.md), [Repository](../concepts/repository.md), [Keep your Groq key safe](../how-to/keep-your-groq-key-safe.md)
