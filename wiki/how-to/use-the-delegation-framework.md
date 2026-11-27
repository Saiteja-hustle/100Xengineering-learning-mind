---
title: Use the AI Delegation Framework
summary: Sort your job's tasks into automate, augment or stays human by one question, can you check it? Write a verifier, then run ten tests.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Use the AI Delegation Framework

A page that helps you decide which of your tasks to hand to AI, which to keep, and how to check the work. [Delegation framework](../../raw/practice/delegation-framework.md#ai-delegation-framework)

## The idea

- Every job is a bundle of tasks. The single question: "can you check that it was done well?" [Delegation framework](../../raw/practice/delegation-framework.md#the-idea)
- Automate: a simple rule can check it. Once AI proves itself, it does the task alone. [Delegation framework](../../raw/practice/delegation-framework.md#the-idea)
- Augment: no rule checks it, but you can write down what a good result looks like. AI drafts and you approve. [Delegation framework](../../raw/practice/delegation-framework.md#the-idea)
- Stays human: nothing can check it reliably, such as a hard conversation, work done by hand, a decision you sign. [Delegation framework](../../raw/practice/delegation-framework.md#the-idea)
- The written check is called a verifier. [Delegation framework](../../raw/practice/delegation-framework.md#the-idea)

## The steps

1. List your tasks from your actual job. Each must repeat (every day or every other day) and matter. Start with three, up to 12, with how often and how long each time. [Step 1](../../raw/practice/delegation-framework.md#step-1-list-your-tasks)
2. Write each task the way you would log it: "send the weekly sales summary to the regional head", not "reporting". [Step 1](../../raw/practice/delegation-framework.md#step-1-list-your-tasks)
3. For each task ask how you would know it was done well. If you can't say, keep it for now. If you can, write the verifier: the checklist a good result has to pass. [Step 2](../../raw/practice/delegation-framework.md#step-2-can-you-check-it)
4. For an amber (automate) task, write the rule a program could run. For a violet (augment) task, write up to three criteria that two reviewers would apply the same way. [Step 2](../../raw/practice/delegation-framework.md#step-2-can-you-check-it)
5. Press Test: Jev checks each verifier is specific enough. A violet task stays with you until its criteria pass. [Step 2](../../raw/practice/delegation-framework.md#step-2-can-you-check-it)
6. Sort: each task lands where its check puts it. Change any colour you disagree with, and say whether a mistake would be cheap to undo. [Step 3](../../raw/practice/delegation-framework.md#step-3-sort-your-tasks)
7. Give one task to an AI tool and run it ten times. Score every run against your verifier. If your data can't leave your machine, pick a tool that runs locally. [Step 4](../../raw/practice/delegation-framework.md#step-4-test-then-learn-from-failures)
8. Keep the failures: correct each one, use it to sharpen your instructions and verifier, then run again. [Step 4](../../raw/practice/delegation-framework.md#step-4-test-then-learn-from-failures)

## Things to know

- The rule: "if you can't check a task, don't automate it". [Step 2](../../raw/practice/delegation-framework.md#step-2-can-you-check-it)
- Whatever AI takes on adds a new task for you: checking its work (coral on the page). [Step 3](../../raw/practice/delegation-framework.md#step-3-sort-your-tasks)
- Example verifier, competitor research for a headphone brand: every rival covered, live sources cited, what changed is flagged, ends with a plan for today. [Step 2](../../raw/practice/delegation-framework.md#step-2-can-you-check-it)
- Jev is an AI model from TypeSafe. Checking needs a Google login, and each person gets 60 checks a day. [Sources](../../raw/practice/delegation-framework.md#sources)
- Sorting uses TypeSafe's Jev 1.13 with seven narrow questions; when answers disagree it asks you instead of guessing. [Sources](../../raw/practice/delegation-framework.md#sources)
- On 300 labelled tasks the sort matches the label 96% of the time (macro-F1 0.96), keeps 92% of tasks that should stay with you, and asks a question on 3%. Verifiers are judged right 97% of the time (19 Oct 2026). [Sources](../../raw/practice/delegation-framework.md#sources)
- Task suggestions come from O*NET 31.0 and a bank of about 1,500 tasks. [Sources](../../raw/practice/delegation-framework.md#sources)
- The idea behind step 2 is Jason Wei's verifier's law: tasks easy to check are the ones AI takes over first. [Sources](../../raw/practice/delegation-framework.md#sources)

## This week

- Pick one task that repeats and matters, write its verifier, hand it to AI for ten test runs. [This week](../../raw/practice/delegation-framework.md#this-week)

See also: [Lecture 1](../lectures/lecture-01.md)
