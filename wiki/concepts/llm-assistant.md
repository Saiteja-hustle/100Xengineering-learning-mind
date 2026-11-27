---
title: LLM assistant
summary: The whole system around the model: client, APIs, data, tools. Lecture 10: the model has no hallucination problem; the LLM assistant does.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# LLM assistant

An LLM assistant is "The whole system around the model: client, APIs, data, tools." Lecture 10. [Lecture 10 notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)

## How Lecture 10 got there

- The question was why models hallucinate, after the track question scored 1 out of 10 with no context. [Lecture 10 notes, 01](../../raw/lectures/lecture-10-notes.md#01-the-test-query)
- Andrej Karpathy's framing: hallucination is all an LLM does; we only call it that when the dream lands somewhere factually wrong. [Lecture 10 notes, 03](../../raw/lectures/lecture-10-notes.md#03-why-models-hallucinate)
- So the model has no hallucination problem; the LLM assistant does. [Lecture 10 notes, 03](../../raw/lectures/lecture-10-notes.md#03-why-models-hallucinate)
- The assistant is the whole system, as in the ChatGPT taken apart in Lecture 2. [Lecture 10 notes, 03](../../raw/lectures/lecture-10-notes.md#03-why-models-hallucinate)

## What it is used for

- It says where to fix a wrong answer: in the system around the model, such as the data it receives. [Lecture 10 notes, 07](../../raw/lectures/lecture-10-notes.md#07-automating-the-paste-a-data-source-and-a-bridge)
- If you need the correct record every time, build an orange system (client, server, database), which returns 404 instead of guessing. [Lecture 10 notes, 03](../../raw/lectures/lecture-10-notes.md#03-why-models-hallucinate)

See also: [Function calling](function-calling.md), [Context](context.md), [Lecture 10](../lectures/lecture-10.md)
