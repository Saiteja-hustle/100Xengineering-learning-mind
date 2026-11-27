---
title: Lecture 9: LLMs from First Principles
summary: Lecture 9 (Fri 30 Oct 2026, both tracks): verifiable means automatable, the track query that hallucinated (1/10 bare, 5 with tracks), Verifier's Rule, Practice set 1.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 9: LLMs from First Principles

Lecture 9, "LLMs from First Principles", was on Fri 30 Oct 2026, combined theory, Arc 2. [Sheet](../../raw/sheet/code-track.md#fri-30-oct-2026--9-llms-from-first-principles)

Both tracks. It asked where the line between rules and prediction sits: default to rules, use an LLM only where the output needs judgment. [Overview](../../raw/lectures/lecture-09-overview.md#llms-from-first-principles)

## What happened, in order

- 01: Client, server, API and data are orange (deterministic); one purple box is the LLM, GPT OSS on GroqCloud. [Notes 01](../../raw/lectures/lecture-09-notes.md#01-six-weeks-on-one-whiteboard)
- 02: The most common mistake: reaching for the LLM first. [Notes 02](../../raw/lectures/lecture-09-notes.md#02-why-the-second-mountain-is-steeper)
- 03: GPT OSS 120B in the Groq playground: text in, text out. [Notes 03](../../raw/lectures/lecture-09-notes.md#03-input-and-output-of-the-bare-model)
- 04: The question put to the model: "Which track should I choose in 100x Engineers cohort?" The shape was right; the tracks it listed do not exist. [Notes 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- 04: The real choice has two axes: career track (entrepreneurship or career acceleration) and execution path (code or no-code). [Notes 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- No score in Lecture 9. The Lecture 10 step scored it: "1 out of 10 bare, 5 with the real tracks pasted in." [Practice set 1, 04](../../raw/practice/lecture-09-practice-set.md#04-after-lecture-10-test-one-task-0-of-2-ready)
- 05: A learner's fix used a system prompt: one purple step makes the system probabilistic. [Notes 05](../../raw/lectures/lecture-09-notes.md#05-can-the-orange-box-fix-it)
- 06: The deterministic answer: one API call, one template, the right answer every time. [Notes 06](../../raw/lectures/lecture-09-notes.md#06-the-deterministic-answer-already-existed)
- 07: "When will I get a job?" has no rule, but a mentor can estimate it. [Notes 07](../../raw/lectures/lecture-09-notes.md#07-where-rules-run-out)
- 08: Can a machine learn judgment? Verification first, data second. [Notes 08](../../raw/lectures/lecture-09-notes.md#08-can-a-machine-learn-judgment)
- 09: Jason Wei's Verifier's Rule now guides the probabilistic half. [Notes 09](../../raw/lectures/lecture-09-notes.md#09-the-verifiers-rule-revisited)
- 10: Aarav's Monday as three atomic tasks, all verifiable. [Notes 10](../../raw/lectures/lecture-09-notes.md#10-aaravs-monday-task-by-task)
- 11: Verifiable is not automated, yet. Karpathy's jagged edge; a nurse's job as a bundle of tasks. [Notes 11](../../raw/lectures/lecture-09-notes.md#11-verifiable-today-automatable-tomorrow)
- 12: Data is bigger than you think; experiment locally on Ollama. [Notes 12](../../raw/lectures/lecture-09-notes.md#12-data-is-bigger-than-you-think)
- 13: Most real tasks are a mix; start deterministic. [Notes 13](../../raw/lectures/lecture-09-notes.md#13-from-the-chat-and-where-this-goes)

## Numbers to remember

- ChatGPT: Postgres underneath at over a billion users. [Notes 01](../../raw/lectures/lecture-09-notes.md#01-six-weeks-on-one-whiteboard)
- Intuition: 30 problem statements over 30 days. Test with five real users. [Notes 06](../../raw/lectures/lecture-09-notes.md#06-the-deterministic-answer-already-existed)
- More than 80% of your week in the automated band: use this module to shift it. [Notes 11](../../raw/lectures/lecture-09-notes.md#11-verifiable-today-automatable-tomorrow)
- FineWeb: 44 TB, 15 trillion tokens; GPT-class and Claude-class models use 10 to 100 times more. [Notes 12](../../raw/lectures/lecture-09-notes.md#12-data-is-bigger-than-you-think)
- Qwen 3.5: 6 to 7 GB, runs on a 16 GB laptop. [Notes 12](../../raw/lectures/lecture-09-notes.md#12-data-is-bigger-than-you-think)

## Words it introduced

- Deterministic system: same input, same output. Probabilistic system: same input, different outputs. [Notes 13](../../raw/lectures/lecture-09-notes.md#13-from-the-chat-and-where-this-goes)
- HLD round: design a system from a problem statement, no code. [Notes 13](../../raw/lectures/lecture-09-notes.md#13-from-the-chat-and-where-this-goes)
- System prompt: an instruction only an LLM can act on. Its presence makes a step purple. [Notes 13](../../raw/lectures/lecture-09-notes.md#13-from-the-chat-and-where-this-goes)
- Jagged edge: AI capability rises unevenly, fastest where outputs are easiest to verify. [Notes 13](../../raw/lectures/lecture-09-notes.md#13-from-the-chat-and-where-this-goes)
- Tokens: words as numbers. [Notes 13](../../raw/lectures/lecture-09-notes.md#13-from-the-chat-and-where-this-goes)
- Hallucination, Verifier's Rule, atomic task, verification by rule and by judgment: idea pages. [Notes 13](../../raw/lectures/lecture-09-notes.md#13-from-the-chat-and-where-this-goes)

## After the lecture

- Practice set 1, "Verify your own job": North Star, then every atomic task from last week with its verifier, bucket and data. [Practice set 1](../../raw/practice/lecture-09-practice-set.md#verify-your-own-job)
- After Lecture 10, test one task bare and with context, scored out of 10. [Practice set 1, 04](../../raw/practice/lecture-09-practice-set.md#04-after-lecture-10-test-one-task-0-of-2-ready)
- Then Practice set 2: "Finish it before Lecture 11, Thu 12 Nov." [Practice set 2](../../raw/practice/practice-set-2-write-the-eval.md#write-the-eval)

## Pages

- Overview: https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/ [raw](../../raw/lectures/lecture-09-overview.md)
- Notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/notes [raw](../../raw/lectures/lecture-09-notes.md)
- Practice set 1: https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/practice-set [raw](../../raw/practice/lecture-09-practice-set.md)
- Practice set 2: https://100x-curriculum.vercel.app/c8/module-2/practice-set-2-write-the-eval/ [raw](../../raw/practice/practice-set-2-write-the-eval.md)

See also: [Write the eval](../how-to/write-the-eval.md), [Verifier's Rule](../concepts/verifiers-rule.md), [Hallucination](../concepts/hallucination.md), [Verification by rule](../concepts/verification-by-rule.md), [Judgment-based verification](../concepts/judgment-based-verification.md), [Atomic task](../concepts/atomic-task.md)
