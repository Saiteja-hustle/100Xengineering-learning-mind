---
title: Lecture 3: Building UI, design to deploy
summary: Lecture 3 (Sat 26 Sep 2026, code track): 10 golden pairs, a verifier, the 17 to 13 vote a follow-up overturned, Gradio in four lines.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 3: Building UI, design to deploy

Lecture 3, Sat 26 Sep 2026, was a separate practical: each track had its own session. [Code track sheet](../../raw/sheet/code-track.md#sat-26-sep-2026--3-building-ui-design-to-deploy)

- Code track: "Building UI: Design to Deploy", tools Python, Gradio or Streamlit, Hugging Face Spaces. [Code track sheet](../../raw/sheet/code-track.md#sat-26-sep-2026--3-building-ui-design-to-deploy)
- No-code track: "PRD to UI design to frontend app", tools Google Stitch, Google AI Studio. [No-code track sheet](../../raw/sheet/no-code-track.md#sat-26-sep-2026--3-prd-to-ui-design-to-frontend-app)
- The notes and practice set here are the code track's, taught by Siddhant Goswami. [Notes](../../raw/lectures/lecture-03-notes.md)
- The question: how do you pick an interface? Answer: write the ideal input and output first, replay what your user does with the output, and the interface falls out of the replay. [Overview](../../raw/lectures/lecture-03-overview.md)

## What happened, in order

- 01: Room check on week 0: more than 10 hands. [Notes 01](../../raw/lectures/lecture-03-notes.md#01-the-room-check-who-had-done-week-0)
- 02: Solve for one named person, not a category. [Notes 02](../../raw/lectures/lecture-03-notes.md#02-start-from-one-person-not-a-persona)
- 03: The cheapest test is three boxes; it passes only if the plan saves about 1 hour a week. [Notes 03](../../raw/lectures/lecture-03-notes.md#03-the-cheapest-test-is-three-boxes-on-a-whiteboard)
- 04: A learner's spec, marked live: observation too generic, hypothesis with no number. [Notes 04](../../raw/lectures/lecture-03-notes.md#04-prateeks-observation-and-the-stranger-test)
- 05: Write 10 to 20 golden pairs before any code. [Notes 05](../../raw/lectures/lecture-03-notes.md#05-ten-golden-pairs-before-one-line-of-code)
- 06: The verifier as a threshold: 15 minutes a day cut to 5 saves 50 minutes a week (pass); cut to 10 saves 25 (fail). [Notes 06](../../raw/lectures/lecture-03-notes.md#06-the-verifier-is-a-threshold-worked-in-minutes)
- 07: TDD, now written in English. [Notes 07](../../raw/lectures/lecture-03-notes.md#07-test-driven-development-written-in-english)
- 08: Text in, text out, so a manual MVP is possible. [Notes 08](../../raw/lectures/lecture-03-notes.md#08-two-systems-one-interface)
- 09: The vote: search box 17, chat 13, form 3. Replaying the follow-up "What does backtesting mean?" made chat the winner. [Notes 09](../../raw/lectures/lecture-03-notes.md#09-the-vote-that-lost)
- 10: Vibe code or first principles: the difference is control. [Notes 10](../../raw/lectures/lecture-03-notes.md#10-vibe-code-or-first-principles-the-difference-is-control)
- 11: Why Python and Gradio. [Notes 11](../../raw/lectures/lecture-03-notes.md#11-why-python-and-why-gradio)
- 12: Gradio Hello World maps to the whiteboard. [Notes 12](../../raw/lectures/lecture-03-notes.md#12-four-lines-that-are-the-whiteboard)
- 13: Setting up: Python, one IDE, `app.py`, `pip install gradio`. [Notes 13](../../raw/lectures/lecture-03-notes.md#13-setting-up-and-the-errors-you-should-want-tonight)
- 14: Q&A: solution-first projects, changing hypotheses, the North Star. [Notes 14](../../raw/lectures/lecture-03-notes.md#14-from-the-qa)

## Numbers to remember

- Assignment 1 deadline: 9 October. [Notes 01](../../raw/lectures/lecture-03-notes.md#01-the-room-check-who-had-done-week-0)
- Aarav's hypothesis: 60% of active students within 90 days; at 10 people, 6 of 10. [Notes 02](../../raw/lectures/lecture-03-notes.md#02-start-from-one-person-not-a-persona)
- Golden dataset: 10 to 20 to start, 100 to 200 for production. [Notes 05](../../raw/lectures/lecture-03-notes.md#05-ten-golden-pairs-before-one-line-of-code)
- About 90% of first problems fit search, form or chat. [Notes 09](../../raw/lectures/lecture-03-notes.md#09-the-vote-that-lost)
- First-time coders across cohorts: about 60-40. [Notes 14](../../raw/lectures/lecture-03-notes.md#14-from-the-qa)

## Words it introduced

- Observation, Hypothesis, Designing, Golden dataset, Verifier, TDD, Spec, User interface, Manual MVP, V0 / MVP, Process, IDE. [Notes 15](../../raw/lectures/lecture-03-notes.md#15-what-to-do-next)
- Process: "The function that turns input into output." [Notes 15](../../raw/lectures/lecture-03-notes.md#15-what-to-do-next)
- IDE: "An editor for reading, writing and reviewing code on your machine." [Notes 15](../../raw/lectures/lecture-03-notes.md#15-what-to-do-next)
- TDD: "Write the test before the software; now the test is often in English." [Notes 15](../../raw/lectures/lecture-03-notes.md#15-what-to-do-next)

## After the lecture

- Practice set "Replay before you render": Track A, your own problem (preferred), or Track B, Aarav's documents with 3 new pairs and a different follow-up. [Practice set 03](../../raw/practice/lecture-03-practice-set.md#03-track-b-aaravs-documents)
- Submit: spec, at least 10 golden pairs, verifier, replay note, localhost screenshots, `app.py`, error log, three-line review. [Practice set 05](../../raw/practice/lecture-03-practice-set.md#05-what-to-submit-0-of-8-ready)
- Gradio only, no deployment yet; post in the code track channel. [Practice set 04](../../raw/practice/lecture-03-practice-set.md#04-rules-of-the-build)
- No due date is written; the next office hour reviews specs and error logs and puts the app on a shareable link. [Practice set 07](../../raw/practice/lecture-03-practice-set.md#07-after-you-submit)

## Pages

- Overview: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-03-building-ui/), [raw](../../raw/lectures/lecture-03-overview.md)
- Notes, with sketches: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-03-building-ui/notes), [raw](../../raw/lectures/lecture-03-notes.md)
- Practice set: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-03-building-ui/practice-set), [raw](../../raw/practice/lecture-03-practice-set.md)
- No-code: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-03-building-ui/notes-no-code), [raw](../../raw/lectures/lecture-03-notes-no-code.md)
- Office hour, Thu 1 Oct 2026: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-03-building-ui/office-hour), [raw](../../raw/practice/lecture-03-office-hour.md)

See also: [No-code](lecture-03-no-code.md), [Lecture 2](lecture-02.md), [Lecture 4](lecture-04.md), [Spec](../concepts/spec.md), [Run a Gradio app locally](../how-to/run-a-gradio-app-locally.md)
