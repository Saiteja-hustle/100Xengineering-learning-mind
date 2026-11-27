---
title: Function calling (tool calling)
summary: The model asks a deterministic server to run a request for it. Lecture 10: tool call, execution environment, the four steps, 13 June 2023.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Function calling (tool calling)

Function calling, also called tool calling: "The model asks a deterministic server to run a request for it and return the result." Lecture 10. [Lecture 10 notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)

## How Lecture 10 got there

- Pasting the curriculum by hand got 7 out of 10; automating it needs a data source and a bridge. [Lecture 10 notes, 07](../../raw/lectures/lecture-10-notes.md#07-automating-the-paste-a-data-source-and-a-bridge)
- An API alone can't be the bridge: the data source is a file, and the model is probabilistic. [Lecture 10 notes, 09](../../raw/lectures/lecture-10-notes.md#09-why-an-api-alone-cant-be-the-bridge)
- JSON was elected as the common language. [Lecture 10 notes, 10](../../raw/lectures/lecture-10-notes.md#10-the-common-language-json)
- Only the server is kept: it runs every operation, speaks JSON, and nothing inside it predicts. [Lecture 10 notes, 11](../../raw/lectures/lecture-10-notes.md#11-the-server-is-the-bridge)
- OpenAI shipped it on 13 June 2023 as function calling. [Lecture 10 notes, 12](../../raw/lectures/lecture-10-notes.md#12-function-calling-the-reverse-call)

## The four steps

1. Request: your app sends the input plus a description of the available functions, in JSON schema. [Lecture 10 notes, 12](../../raw/lectures/lecture-10-notes.md#12-function-calling-the-reverse-call)
2. Decision: the model decides whether it needs a tool and, if so, emits a tool call. [Lecture 10 notes, 12](../../raw/lectures/lecture-10-notes.md#12-function-calling-the-reverse-call)
3. Execution: your backend, the execution environment, runs the real query or API call. [Lecture 10 notes, 12](../../raw/lectures/lecture-10-notes.md#12-function-calling-the-reverse-call)
4. Response: the backend sends the result back, and the model turns it into an answer. [Lecture 10 notes, 12](../../raw/lectures/lecture-10-notes.md#12-function-calling-the-reverse-call)

## Words that go with it

- Tool call: "The model's JSON naming the function and its arguments." [Lecture 10 notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)
- Execution environment: "Your backend: runs the tool call and returns the result." [Lecture 10 notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)
- Data source: "The trusted store that must hold the context before any bridge can help." [Lecture 10 notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)

## What is new about it

- Only the direction: until now your server called the model; now the model asks the server to make a request for it. [Lecture 10 notes, 12](../../raw/lectures/lecture-10-notes.md#12-function-calling-the-reverse-call)
- MCP and agent-to-agent communication build on this. [Lecture 10 notes, 12](../../raw/lectures/lecture-10-notes.md#12-function-calling-the-reverse-call)
- "When an agent fails, check that handoff first." [Lecture 10 notes, 12](../../raw/lectures/lecture-10-notes.md#12-function-calling-the-reverse-call)

## Common mistake

- Saying "connect it with an API" out of habit; first ask what is being connected and how each side communicates. [Lecture 10 notes, 09](../../raw/lectures/lecture-10-notes.md#09-why-an-api-alone-cant-be-the-bridge)
- Letting the model route in English among many tools; routing is where you want no creativity, so move that decision to the server. [Lecture 10 notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)

See also: [Tool](tool.md), [Tool card](tool-card.md), [API](api.md), [Common language](common-language.md), [Lecture 10](../lectures/lecture-10.md)
