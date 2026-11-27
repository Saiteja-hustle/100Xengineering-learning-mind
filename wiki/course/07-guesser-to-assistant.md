---
title: Chapter 7: How does a guesser become an assistant?
summary: Course chapter 7 (assistant, 7 lessons, about 18 min): pre-training, base model, supervised fine-tuning, RLHF and the judge, what can be checked, evals, Principle 12.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Chapter 7: How does a guesser become an assistant?

Chapter 7 of From Sand to Language Models, "assistant": 7 lessons, about 18 min. [Course page, The course](../../raw/course/index.md#the-course)

It answers: all that money buys a machine that guesses the next token and nothing more. Yet. [Course page, The course](../../raw/course/index.md#the-course)

Why a chat model answers you instead of rambling on, and how an eval gets you better output from it. [7.1](../../raw/course/07-guesser-to-assistant/index.md)

## The lessons, in order

- [7.1 A guesser, not an assistant](../../raw/course/07-guesser-to-assistant/index.md): everything so far is pre-training; the text graded itself. On the web a question is often followed by another question, so the model guesses well and still does not answer you.
- [7.2 Fine-tuning: example answers](../../raw/course/07-guesser-to-assistant/fine-tuning-example-answers.md): a few tens of thousands of instructions, each with an ideal response. The dials learn a shape, not facts: a question, then an answer, then stop. This is supervised fine-tuning.
- [7.3 RLHF: when nobody can write the answer](../../raw/course/07-guesser-to-assistant/when-nobody-can-write-the-answer.md): helpful, honest and safe cannot be an answer key, but people can pick the better of two. A smaller model, the judge, learns their picks and scores the big model.
- [7.4 Same loop, different teachers](../../raw/course/07-guesser-to-assistant/same-loop-different-teachers.md): feedback comes from the text itself, then an answer a person wrote, then a judge. Only the feedback changes. That recipe, in November 2022, produced ChatGPT.
- [7.5 What can be checked](../../raw/course/07-guesser-to-assistant/what-can-be-checked.md): solve `2x + 6 = 14` checks itself; a good email needs judgment. In competition maths models reached gold-medal scores at the International Mathematical Olympiad in about two years.
- [7.5, Principle 12](../../raw/course/07-guesser-to-assistant/what-can-be-checked.md): A machine learns what you can check. The easier the check, the faster it learns.
- [7.6 Evals: write the check yourself](../../raw/course/07-guesser-to-assistant/write-the-check-yourself.md): a goal with no way to measure it gets flat output. Collect your ten best emails (a golden dataset), write down what good looks like, and any output can be scored. You wrote one in Practice set 2.
- [7.7 Check yourself](../../raw/course/07-guesser-to-assistant/check-yourself.md): questions on the chapter. For better marketing copy, build an eval first. A language model is the third interface, and it is never a database.

## Words it names

- Pre-training: the first, huge stage: self-supervised learning on the web. [7.7](../../raw/course/07-guesser-to-assistant/check-yourself.md)
- Base model: a pre-trained model that only continues text. [7.7](../../raw/course/07-guesser-to-assistant/check-yourself.md)
- Supervised fine-tuning: a short second stage on instruction and ideal-response pairs. [7.7](../../raw/course/07-guesser-to-assistant/check-yourself.md)
- RLHF: training against a judge that learned which answers people prefer. [7.7](../../raw/course/07-guesser-to-assistant/check-yourself.md)
- Judge: a second, smaller model that learns to predict which answer people pick. [7.3](../../raw/course/07-guesser-to-assistant/when-nobody-can-write-the-answer.md)
- Eval: a written, scoreable definition of good for a task. [7.7](../../raw/course/07-guesser-to-assistant/check-yourself.md)

See also: [About the course](about-the-course.md), [Chapter 6](06-what-hardware-powers-llms.md), [Chapter 8](08-what-llms-learn-from-now.md)
