---
title: The track question
summary: The one question the model was asked in Lectures 9 to 12, which track to choose: exact wordings, invented tracks, scores 1, 5, 7, fix.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# The track question

From Lecture 9 to Lecture 12 the course kept asking a model one question about choosing a track in 100x. "Since Lecture 9 you have asked a model one question: which track should I choose?" [Lecture 12 notes](../../raw/lectures/lecture-12-notes.md#one-tool-call-then-an-mcp-server)

## The right answer

- The real choice has two axes: a career track (entrepreneurship or career acceleration, set by your North Star) and an execution path (code or no-code, set by your background). [Lecture 9 notes, 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- Lecture 10 names them: two career tracks (Entrepreneurship, Career Accelerator) and two execution paths (Code, No Code). [Lecture 10 notes, 01](../../raw/lectures/lecture-10-notes.md#01-the-test-query)

## Lecture 9 (Fri 30 Oct): it breaks

- Wording: "Which track should I choose in 100x Engineers cohort?" [Lecture 9 notes, 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- The shape was right (a decision framework, assessment questions, a checklist); the tracks were not: front-end, back-end, full-stack, data and ML, DevOps, product, security. [Lecture 9 notes, 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- "Right template, wrong data: hallucination." [Lecture 9 notes, 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- A learner's fix (scrape, store a file, a system prompt to read it) has one step only an LLM can do, so the system is probabilistic. [Lecture 9 notes, 05](../../raw/lectures/lecture-09-notes.md#05-can-the-orange-box-fix-it)
- The deterministic answer: fetch the track data from the curriculum's database into a template. "One API call, one template, the right answer every time." [Lecture 9 notes, 06](../../raw/lectures/lecture-09-notes.md#06-the-deterministic-answer-already-existed)
- The same student's next question, "When will I get a job?", has no rule; a mentor can estimate it. [Lecture 9 notes, 07](../../raw/lectures/lecture-09-notes.md#07-where-rules-run-out)

## Lecture 10 (Sat 31 Oct): scored, then diagnosed

- Same wording, on GPT-OSS 120B in the GroqCloud playground. [Lecture 10 notes, 01](../../raw/lectures/lecture-10-notes.md#01-the-test-query)
- Scores out of 10: no context 1; a short block on the real tracks 5; the full C8 curriculum as CSV 7, still naming Zapier. [Lecture 10 notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)
- Golden pair: the ideal output is the 7-out-of-10 answer with the untaught tools removed. The cause: the curriculum never names a UI builder; adding Lovable, Google AI Studio, Antigravity closes the gap. [Lecture 10 notes, 06](../../raw/lectures/lecture-10-notes.md#06-diagnose-with-a-golden-pair)
- The live challenge: reach 7 out of 10 with no pasting. [Lecture 10 notes, 07](../../raw/lectures/lecture-10-notes.md#07-automating-the-paste-a-data-source-and-a-bridge)
- Practice set 1 copies the method to your own task and quotes the lecture's run as "1 out of 10 bare, 5 with the real tracks pasted in." [Practice set 1, 04](../../raw/practice/lecture-09-practice-set.md#04-after-lecture-10-test-one-task-0-of-2-ready)

## Office hour (Tue 3 Nov)

- "Which track should I choose?" is the worked example of ideal input, ideal output, the model's output and the difference. [Office hour, 02](../../raw/practice/lecture-10-office-hour.md#02-it-is-the-sheet-you-are-filling)

## Lecture 11 (Fri 13 Nov): the recap

- Wording: "Which execution track should I choose in 100x?" with the scores 1, 5 and 7. [Lecture 11 notes, 02](../../raw/lectures/lecture-11-notes.md#02-from-lecture-10-the-llm-fills-gaps)
- The bench moves to a new question: "When is Lecture 12 of 100xEngineers Cohort 8, and what is it about?" [Tool Bench notes, 02](../../raw/lectures/lecture-11-bench-notes.md#02-ask-nothing-reaches-the-sheet)

## Lecture 12 (Sat 14 Nov, code track): a tool answers it

- Wording in `tool_call.py`: "Which track should I choose in the 100xEngineers cohort?" [Lecture 12 notes, 03](../../raw/lectures/lecture-12-notes.md#03-step-1-the-tool-call)
- The tool `get_lectures(track)` reads one track's tab of the curriculum sheet. [Lecture 12 notes, 01](../../raw/lectures/lecture-12-notes.md#01-step-1-the-function)
- The model asked twice, once per track; every tool it named is in the sheet. [Lecture 12 notes, 03](../../raw/lectures/lecture-12-notes.md#03-step-1-the-tool-call)

## After Lecture 12

- Lectures 13 and 14 ask "Which lecture teaches Verifier's Law?" instead. [Lecture 13 notes, 02](../../raw/lectures/lecture-13-notes.md#02-break-it-a-question-with-no-number), [Lecture 14 notes, 01](../../raw/lectures/lecture-14-notes.md#01-the-pile-and-the-ten-questions)

See also: [Scoreboards](scoreboards.md), [Hallucination](../concepts/hallucination.md), [Golden pair](../concepts/golden-pair.md), [Lecture 09](../lectures/lecture-09.md), [Lecture 10](../lectures/lecture-10.md), [Lecture 12](../lectures/lecture-12.md)
