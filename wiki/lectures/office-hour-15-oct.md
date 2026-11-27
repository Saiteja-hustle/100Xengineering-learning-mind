---
title: Office hour, Thu 15 Oct 2026: Write the Logic Before the Code
summary: Office hour (Thu 15 Oct 2026, after Lecture 6, both tracks): pseudocode as sequence, selection and repetition; three levels of asking an LLM; Q&A on keys, tables, security and when to start building.
updated: 2026-11-27
written_by: Claude (Fable 5.2)
approved_by: Siddhant, 2026-11-27
---

# Office hour, Thu 15 Oct 2026: Write the Logic Before the Code

This office hour practised the step before any prompt: writing down what a feature must do, in order. A login, a cup of coffee and a shopping cart were written as plain steps, then came questions on keys, tables and security. [Office hour](../../raw/practice/lecture-06-office-hour.md#write-the-logic-before-the-code)

## What was asked and answered, in order

- "What happens when someone clicks the login button?" Four steps: check the email has the right form, send the email and password to be checked, show an error if they are wrong, open the dashboard if they are right. Nothing here is code. [Office hour, 01](../../raw/practice/lecture-06-office-hour.md#01-what-happens-when-you-click-log-in)
- Black coffee showed the three moves every program is made of: do this, then that; choose a path; do it again. [Office hour, 02](../../raw/practice/lecture-06-office-hour.md#02-black-coffee-in-three-moves)
- Pseudocode adds precision: nothing is left for the LLM to guess. Any feature sorts into four parts: input, process, decision, output. Order matters, and write every "if not". [Office hour, 03](../../raw/practice/lecture-06-office-hour.md#03-one-rule-said-two-ways)
- Three levels of asking an LLM: "Build a student management app."; name the feature, the tools and what must be handled; write the steps yourself. "The LLM can write the code. The steps are yours." [Office hour, 04](../../raw/practice/lecture-06-office-hour.md#04-three-levels-of-asking)
- Q&A: in Lecture 7 the function sits behind one address on your server, and the Groq key stays there. On security: add barriers until getting in costs more than it is worth, and stop there. "My plan is written. When do I start building?" Now. [Office hour, 05](../../raw/practice/lecture-06-office-hour.md#05-from-the-qa)

## Words it introduced

- Sequence: "Steps done one after another, in a fixed order." [Office hour, 05](../../raw/practice/lecture-06-office-hour.md#05-from-the-qa)
- Selection: "A step that picks one path or another: if this, do that, else do the other." [Office hour, 05](../../raw/practice/lecture-06-office-hour.md#05-from-the-qa)
- Repetition: "A step done again and again until something is true, or once for each item in a list." [Office hour, 05](../../raw/practice/lecture-06-office-hour.md#05-from-the-qa)
- Pseudocode: "The steps of a feature written in plain English, in order, with no programming language." [Office hour, 05](../../raw/practice/lecture-06-office-hour.md#05-from-the-qa)

## After the office hour

- Write pseudocode for three features before you open any tool: a login page, Add to cart on a shopping site, registering a student. [Office hour, 06](../../raw/practice/lecture-06-office-hour.md#06-your-turn-three-to-write)
- Then do the same for the next feature of your own app, and paste those steps into Antigravity as the prompt. [Office hour, 06](../../raw/practice/lecture-06-office-hour.md#06-your-turn-three-to-write)

## Pages

- Office hour recap: https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/office-hour [source](../../raw/practice/lecture-06-office-hour.md)

See also: [Lecture 6](lecture-06.md), [Lecture 7](lecture-07.md), [Input, process, output](../concepts/input-process-output.md), [Keep your Groq key safe](../how-to/keep-your-groq-key-safe.md), [Decide what your app stores](../how-to/decide-what-your-app-stores.md)
