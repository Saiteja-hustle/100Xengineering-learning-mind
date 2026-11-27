---
title: Pydantic
summary: Pydantic, from Lecture 7: the data validation library FastAPI uses, the traffic police for everything that arrives at your route.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Pydantic

Pydantic is "The data validation library FastAPI uses. The traffic police for everything that arrives." [Lecture 7 notes, 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)

## How Lecture 7 derived it

- Policy versus enforcement: wearing a helmet is policy, the traffic police on the road is enforcement. Without the police, the rule is a wish. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- Your route is a promise to the whole internet. Someone will send an image, a video, nothing, and deterministic code throws. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- `WorkflowIn` says the package must have a `workflow` and it must be text. Anything else is rejected with an error that names the rule broken. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)

## Why it matters beyond APIs

- Lecture 1 said an interface is a common language plus rules. HTTP and JSON are the language; this is the first rule you enforce. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)
- The same layer sits between an agent and your software, because agents are predictive and can be social-engineered. [Lecture 7 notes, 07](../../raw/lectures/lecture-07-notes.md#07-step-03--the-function-behind-an-api)

## Common mistake

- When testing the live route, the field name must match `WorkflowIn` exactly. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)

See also: [FastAPI](fastapi.md), [Interface](interface.md), [Lecture 7](../lectures/lecture-07.md)
