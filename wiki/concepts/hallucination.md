---
title: Hallucination
summary: Lecture 9: a response with the right shape and the wrong data; the track query that listed tracks that do not exist.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Hallucination

A response with the right shape and the wrong data. Lecture 9 named it. [Lecture 9 notes, 13](../../raw/lectures/lecture-09-notes.md#13-from-the-chat-and-where-this-goes)

## How Lecture 9 got there

- The model was asked: "Which track should I choose in 100x Engineers cohort?" [Lecture 9 notes, 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- The shape was right: a decision framework, assessment questions, a mapping from answers to tracks, a checklist. [Lecture 9 notes, 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- The data was wrong: front-end, back-end, full-stack, data and ML, DevOps, product, security. None of them exist. [Lecture 9 notes, 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- "Right template, wrong data: hallucination." The sketch notes that missing data caused it. [Lecture 9 notes, 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- Scored later: "1 out of 10 bare, 5 with the real tracks pasted in." [Practice set 1, 04](../../raw/practice/lecture-09-practice-set.md#04-after-lecture-10-test-one-task-0-of-2-ready)

## What it means for building

- It is why this model, as is, cannot be the career coach on the 100x website. [Lecture 9 notes, 04](../../raw/lectures/lecture-09-notes.md#04-the-query-that-broke-it)
- The deterministic fix: a template plus track data fetched from the database. One API call, one template, the right answer every time. [Lecture 9 notes, 06](../../raw/lectures/lecture-09-notes.md#06-the-deterministic-answer-already-existed)
- A learner noted that context bloats and models hallucinate more as it grows. [Lecture 9 notes, 08](../../raw/lectures/lecture-09-notes.md#08-can-a-machine-learn-judgment)

See also: [Lecture 9](../lectures/lecture-09.md)
