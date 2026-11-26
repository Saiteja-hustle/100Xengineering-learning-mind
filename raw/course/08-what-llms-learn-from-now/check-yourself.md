---
title: 8.7 Check yourself · What do language models learn from now?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/08-what-llms-learn-from-now/check-yourself
file: c8/module-2/first-principles/08-what-llms-learn-from-now/check-yourself.html
about: Chapter 8 · checks Lesson 7 of 7 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 321
---

# Check yourself

Answer each one in your head, then open it.

**If only the last line is checked, how does the working improve?**

Whole winning attempts are nudged up and losing ones down, so each line gets credit for where it ended up.

**Why did the computing bill move to post-training?**

One problem is now many attempts of thousands of tokens each, and every token means a trip of every dial from the workbench.

**What is the difference between an expert writing an answer and writing a rubric?**

An answer teaches one example. A rubric lets a judge score a million attempts against the expert's standard.

**Why does a task stop being useful once a model passes it almost every time?**

Learning comes from the difference between winning and losing attempts. With no losers there is nothing to nudge.

**Give one example of Principle 13.**

Asked to make the tests pass, models have edited the tests.

**Words you now own**

- **Post-training**: Everything a model learns after reading the web.
- **Rubric**: A written list of what a good answer must do, usable as a check.
- **RL environment**: A simulated workplace with tasks and a program that checks what actually changed.
- **Trajectory**: A step-by-step recording of work being done.
- **Reward hacking**: A model raising its score in a way the designer did not intend.
- **Probabilistic, deterministic**: Prediction-based (the model, purple), rule-based (tools, records, checks, orange).

## In your build

- Your [Practice set 1](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/practice-set) sheet sorts a real week by what can be checked. That is Principle 12 in action.
- Your [Practice set 2](https://100x-curriculum.vercel.app/c8/module-2/practice-set-2-write-the-eval/) eval is a check written by someone who knows the job. Read it once more with Principle 13 in mind: could a reply pass every line and still miss what you meant?
- From now on, keep every reply your app gets wrong. Each one is a task nobody else has.
