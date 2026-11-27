---
title: Verification by rule
summary: Lecture 9: the output can be checked by writing rules, like 1 + 2 = 3; you can use an LLM but do not need one.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Verification by rule

The output can be checked by writing rules, like 1 + 2 = 3. Lecture 9. [Lecture 9 notes, 13](../../raw/lectures/lecture-09-notes.md#13-from-the-chat-and-where-this-goes)

## How Lecture 9 got there

- An app that adds two numbers: 1 + 2 is always 3. You can use an LLM; you do not need one. [Lecture 9 notes, 07](../../raw/lectures/lecture-09-notes.md#07-where-rules-run-out)
- Its opposite came from "When will I get a job?": no database holds the answer, no template produces it. [Lecture 9 notes, 07](../../raw/lectures/lecture-09-notes.md#07-where-rules-run-out)
- Aarav's first Monday task, collecting last quarter's data, is verifiable by rule: total sales minus Q1 and Q2 must equal the Q3 figure collected. [Lecture 9 notes, 10](../../raw/lectures/lecture-09-notes.md#10-aaravs-monday-task-by-task)

## What it is used for

- Start left of the line. Move a step into the purple box only when you cannot verify its output with rules. [Lecture 9 notes, 02](../../raw/lectures/lecture-09-notes.md#02-why-the-second-mountain-is-steeper)
- Given two equal solutions, the rule-based one wins: reproducible, cheaper, predictable at scale. [Lecture 9 notes, 02](../../raw/lectures/lecture-09-notes.md#02-why-the-second-mountain-is-steeper)
- In Practice set 1: if a script or formula can produce it, no LLM. [Practice set 1, 03](../../raw/practice/lecture-09-practice-set.md#03-rules)

## Common mistake

- Reaching for the LLM first, even for jobs it is bad at, like storing information. [Lecture 9 notes, 02](../../raw/lectures/lecture-09-notes.md#02-why-the-second-mountain-is-steeper)

See also: [Judgment-based verification](judgment-based-verification.md), [Verifier](verifier.md), [Lecture 9](../lectures/lecture-09.md)
