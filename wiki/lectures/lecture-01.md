---
title: Lecture 1: Orientation and State of AI 2026
summary: Lecture 1 (Sat 19 Sep 2026, both tracks): the Verifier's Law, the 2% editor project, the verify game, the three boxes, golden pairs task.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 1: Orientation and State of AI 2026

Held Sat 19 Sep 2026, both tracks, combined theory. [Sheet, code track](../../raw/sheet/code-track.md#sat-19-sep-2026--1-orientation-and-state-of-ai-2026)

Question: why do models improve while businesses earn little from them? Answer: "a verifier gap". [Overview](../../raw/lectures/lecture-01-overview.md#orientation-and-state-of-ai-2026)

## What happened, in order

- Week 0: Assignment 1 observation and discovery done, MVP plan still to do. 56 unique industries in the room. [Notes 01](../../raw/lectures/lecture-01-notes.md#01-where-we-stood-week-0-two-of-three-done)
- A 2023 newspaper project aimed at 10 percent of P&L in time saved and got 2% after eight months. An editor: "this is good, but I still have to spend my time on it". [Notes 02](../../raw/lectures/lecture-01-notes.md#02-one-sentence-from-an-editor-2023)
- The room's diagnoses (wrong metric, incomplete brief, stakeholders) were true but not the load-bearing failure. [Notes 03](../../raw/lectures/lecture-01-notes.md#03-the-room-diagnoses-it)
- Four easy answers were killed: a better model, better prompts, more data (the fine-tune did worse), more time. [Notes 04](../../raw/lectures/lecture-01-notes.md#04-killing-the-four-easy-answers)
- Missing: only the editors knew what a good article looked like, unwritten, so checking cost as much as writing. Hence the Verifier's Law. [Notes 05](../../raw/lectures/lecture-01-notes.md#05-what-was-actually-missing)
- Two reports: capability climbs, EBIT stays flat. [Notes 06](../../raw/lectures/lecture-01-notes.md#06-same-failure-at-scale-two-reports)
- Over 5.5 billion dollars in one quarter went to engineers inside enterprises, not models. [Notes 07](../../raw/lectures/lecture-01-notes.md#07-follow-the-money)
- Verifier example: 15 Ogilvy-inspired criteria scoring copy out of 100, looped until the threshold. [Notes 08](../../raw/lectures/lecture-01-notes.md#08-what-a-verifier-looks-like-ogilvy-in-15-criteria)
- Round one: an app that adds two numbers gave input, process, output and the golden dataset. [Notes 09](../../raw/lectures/lecture-01-notes.md#09-the-verify-game-round-one-an-app-that-adds-two-numbers)
- Round two: high school exam, pass mark 33 percent, score 80 percent, output yes. A rule-based verifier. [Notes 10](../../raw/lectures/lecture-01-notes.md#10-round-two-has-someone-cleared-the-high-school-exam)
- Round three: a Rolls-Royce refund, about 7.5 crore. A rule can be gamed, so ask a support executive with ten years of refunds: judgment. [Notes 11](../../raw/lectures/lecture-01-notes.md#11-round-three-a-million-dollar-refund)
- The three boxes: verifiable by a rule (weeks 1 to 4), by judgment (weeks 4 to 8), by nothing yet (the last 4 weeks). [Notes 12](../../raw/lectures/lecture-01-notes.md#12-the-three-boxes-the-next-eight-weeks)

## Numbers to remember

- McKinsey 2026: 1,719 respondents; 80% say AI improved their productivity; 37% report any positive EBIT contribution; 6% high performers. [Notes 06](../../raw/lectures/lecture-01-notes.md#06-same-failure-at-scale-two-reports)
- Stanford HAI 2026: SWE-bench Verified about 60% to near 100%; 88% of organisations adopted AI; $285.9B US private AI investment in 2025. [Notes 06](../../raw/lectures/lecture-01-notes.md#06-same-failure-at-scale-two-reports)
- FDE roles grew about 1,000%. [Notes 04](../../raw/lectures/lecture-01-notes.md#04-killing-the-four-easy-answers)
- Ode: $1.5B; OpenAI: $4B+, about 150 FDEs; Accenture and Google Cloud: up to 1,000 FDEs. [Notes 07](../../raw/lectures/lecture-01-notes.md#07-follow-the-money)

## Words it introduced

- Verifier: "A written judgment of how you decide an output is good, usable by a stranger or a model without you." [Notes 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)
- Deterministic system: verifiable by a rule. Probabilistic system: output varies for the same input. [Notes 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)
- Human in the loop: where judgment cannot be articulated, so cannot transfer to a model. [Notes 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)
- Loop engineering: designing the loop of verifier, threshold, improve, re-score, stop. [Notes 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)
- Catastrophic forgetting: full fine-tuning overwrites weights holding prior knowledge. [Notes 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)
- FDE: forward-deployed engineer, placed inside an enterprise. [Notes 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)

## After the lecture

- Assignment 1 step three: publish your MVP tracker. Due Fri 9 Oct. [Notes 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)
- Name your high-judgment task in one line: input, process, output. [Notes 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)
- Write three golden pairs by hand, plus one you would reject. No LLM. [Notes 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)
- Stranger test: if someone outside your field cannot verify an output without asking you, it is not a verifier yet. [Notes 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)

## Pages

- Overview: one-line summary, links into the notes, "Done equals". [Public page](https://100x-curriculum.vercel.app/c8/module-2/lecture-01-orientation/), [raw](../../raw/lectures/lecture-01-overview.md)
- Notes: what was said, with whiteboard sketches. [Public page](https://100x-curriculum.vercel.app/c8/module-2/lecture-01-orientation/notes), [raw](../../raw/lectures/lecture-01-notes.md)
- Office hour, Tue 22 Sep 2026: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-01-orientation/office-hour), [raw](../../raw/practice/lecture-01-office-hour.md)

See also: [The Verifier's Law](../concepts/verifiers-law.md), [Verifier](../concepts/verifier.md), [Golden dataset](../concepts/golden-dataset.md), [Input, process, output](../concepts/input-process-output.md), [Judgment-based verification](../concepts/judgment-based-verification.md), [Lecture 2](lecture-02.md)
