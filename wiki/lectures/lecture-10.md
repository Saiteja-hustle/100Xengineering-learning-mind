---
title: Lecture 10: Tool calling and MCP
summary: Lecture 10 (Sat 31 Oct 2026, both tracks): the track question scored 1, 5, 7 out of 10; golden pair; function calling as the reverse call.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 10: Tool calling and MCP

Lecture 10, Tool calling and MCP, was held on Sat 31 Oct 2026 for both tracks, as combined theory. [Sheet, code track](../../raw/sheet/code-track.md#sat-31-oct-2026--10-tool-calling-and-mcp)

It kept asking GPT-OSS 120B one question, "Which track should I choose in 100x Engineers cohort?", to find why the answer was made up and how to supply the missing context automatically. [Notes, 01](../../raw/lectures/lecture-10-notes.md#01-the-test-query)

## What happened, in order

- The bare model invented tracks: 1 out of 10, a hallucination. [Notes, 01](../../raw/lectures/lecture-10-notes.md#01-the-test-query)
- A short block on the real tracks scored 5; the full C8 curriculum as CSV text scored 7, still naming Zapier. [Notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)
- Andrej Karpathy's framing: the model has no hallucination problem; the LLM assistant does. [Notes, 03](../../raw/lectures/lecture-10-notes.md#03-why-models-hallucinate)
- In OpenOrca training data, fewer than 5% of records were the model saying it doesn't know. [Notes, 04](../../raw/lectures/lecture-10-notes.md#04-trained-never-to-say-no)
- A better prompt or temperature at 0 did not remove it. [Notes, 05](../../raw/lectures/lecture-10-notes.md#05-two-fixes-that-dont-work-alone)
- A golden pair found the cause: the curriculum never names a UI builder; adding Lovable, Google AI Studio, Antigravity closes the gap. [Notes, 06](../../raw/lectures/lecture-10-notes.md#06-diagnose-with-a-golden-pair)
- Automating the paste needs a data source and a bridge; almost nobody finished the live challenge. [Notes, 07](../../raw/lectures/lecture-10-notes.md#07-automating-the-paste-a-data-source-and-a-bridge)
- An API alone can't be the bridge: the file can't send requests, the model is probabilistic. [Notes, 09](../../raw/lectures/lecture-10-notes.md#09-why-an-api-alone-cant-be-the-bridge)
- JSON was elected as the common language; only the server is kept as the bridge. [Notes, 11](../../raw/lectures/lecture-10-notes.md#11-the-server-is-the-bridge)
- Function calling, shipped by OpenAI on 13 June 2023: the model asks the server to act for it. [Notes, 12](../../raw/lectures/lecture-10-notes.md#12-function-calling-the-reverse-call)
- Q&A: let the server search a keyword list per source instead of routing in English; this is indexing. [Notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)

## Numbers to remember

- Scores for the same question: 1 (no context), 5 (real tracks), 7 (full curriculum CSV). [Notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)
- The real tracks: two career tracks (Entrepreneurship, Career Accelerator) and two execution paths (Code, No Code). [Notes, 01](../../raw/lectures/lecture-10-notes.md#01-the-test-query)
- OpenOrca: about 2.9 million records; of roughly 30,000 scrolled, fewer than 5% declined. [Notes, 04](../../raw/lectures/lecture-10-notes.md#04-trained-never-to-say-no)

## Words it introduced

- Golden pair: the ideal input and the ideal output, written before the run; one golden dataset entry. [Notes, 06](../../raw/lectures/lecture-10-notes.md#06-diagnose-with-a-golden-pair)
- Hallucination: "A confident answer that lands in factually wrong territory." [Notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)
- LLM assistant: "The whole system around the model: client, APIs, data, tools." [Notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)
- Context: "The data that reaches the model inside its context window." [Notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)
- Temperature: "Controls randomness in the output." [Notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)
- Data source: "The trusted store that must hold the context before any bridge can help." [Notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)
- Function calling (tool calling): the model asks a deterministic server to run a request for it. [Notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)
- Tool call: "The model's JSON naming the function and its arguments." [Notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)
- Execution environment: your backend, which runs the tool call and returns the result. [Notes, 13](../../raw/lectures/lecture-10-notes.md#13-from-the-qa)

## After the lecture

- One step is added to Practice set 1: pick one Automate or Augment task and write its golden pair first. [Notes, 14](../../raw/lectures/lecture-10-notes.md#14-practice)
- Run it bare, then with context, in the GroqCloud playground; score both out of 10 and note what was missing. [Notes, 14](../../raw/lectures/lecture-10-notes.md#14-practice)
- Then Practice set 2, write the eval: about 45 minutes, in a new tab of the sheet. [Notes, 14](../../raw/lectures/lecture-10-notes.md#14-practice)
- Due: "Finish it before Lecture 11, Thu 12 Nov." [Office hour, 06](../../raw/practice/lecture-10-office-hour.md#06-next-practice-set-2-write-the-eval)

## Pages

- Overview: https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/ [source](../../raw/lectures/lecture-10-overview.md)
- Notes, with sketches: https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes [source](../../raw/lectures/lecture-10-notes.md)
- Office hour, Tue 3 Nov 2026: https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/office-hour [source](../../raw/practice/lecture-10-office-hour.md)

See also: [Golden dataset](../concepts/golden-dataset.md), [Golden pair](../concepts/golden-pair.md), [Function calling](../concepts/function-calling.md), [Practice set 2](../how-to/practice-set-2-write-the-eval.md)
