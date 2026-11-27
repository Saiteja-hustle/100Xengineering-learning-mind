---
title: Business logic
summary: Business logic, from Lecture 7: the one function that takes the input and makes the output, such as Aarav's diagnose(workflow). Deploy it first.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Business logic

Business logic is "The one function that takes the input and makes the output. Everything else is around it." [Lecture 7 notes, 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)

## How Lecture 7 derived it

- Strip Gradio to what it hides: a text area, a button, a box for the answer, one fetch. [Lecture 7 notes, 05](../../raw/lectures/lecture-07-notes.md#05-step-01--the-leak)
- Remove every cushion and one function is left: `diagnose(workflow)` takes text in, returns a plan. Everything else was decoration. [Lecture 7 notes, 06](../../raw/lectures/lecture-07-notes.md#06-step-02--strip-it-to-the-function)

## What it is for

- It is what you deploy first, not the UI. [Lecture 7 notes, 06](../../raw/lectures/lecture-07-notes.md#06-step-02--strip-it-to-the-function)
- Strip your own app the same way. In English first: the input, the output, the process in between. Then replace the body of the function. [Lecture 7 notes, 06](../../raw/lectures/lecture-07-notes.md#06-step-02--strip-it-to-the-function)
- The file is a template: Groq today, a CRM or mail API tomorrow. [Lecture 7 notes, 06](../../raw/lectures/lecture-07-notes.md#06-step-02--strip-it-to-the-function)
- Rule from the practice set: one function first. If it does not run from the terminal, nothing above it will. [Practice set, 05](../../raw/practice/lecture-07-practice-set.md#05-rules)
- Writing your function is yours, not your LLM's. [Practice set, 05](../../raw/practice/lecture-07-practice-set.md#05-rules)

See also: [Lecture 7](../lectures/lecture-07.md), [FastAPI](fastapi.md)
