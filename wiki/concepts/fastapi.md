---
title: FastAPI
summary: FastAPI, from Lecture 7: the Python framework that turns a function into an endpoint in four lines and documents it at /docs.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# FastAPI

FastAPI is "The Python framework that turns a function into an endpoint in four lines, and documents it at `/docs`." [Lecture 7 notes, 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)

## How Lecture 7 used it

- Step 03 put Aarav's `diagnose(workflow)` behind a route: action POST, address `/api/diagnose`. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- The four lines: import, `app = FastAPI()`, a decorator with the action and the address, the function under it. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- `/api/` keeps every endpoint in one folder, separate from static files. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- Run it with `uvicorn api.index:app --reload` from inside `03-fastapi`. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- Open `/docs`: FastAPI lists every route and its input type. Free documentation. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- Vercel detects FastAPI when you deploy. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)

## Advice from the lecture

- Read the FastAPI tutorial before asking an LLM to write it. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- The practice set asks for a `/docs` screenshot showing a POST route and its input model. [Practice set, 01](../../raw/practice/lecture-07-practice-set.md#01-what-to-submit-0-of-5-ready)

See also: [Pydantic](pydantic.md), [API](api.md), [Lecture 7](../lectures/lecture-07.md)
