---
title: 7.7 Check yourself · How does a guesser become an assistant?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/07-guesser-to-assistant/check-yourself
file: c8/module-2/first-principles/07-guesser-to-assistant/check-yourself.html
about: Chapter 7 · assistant Lesson 7 of 7 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 274
---

# Check yourself

Answer each one in your head, then open it.

**Fine-tuning uses tiny data compared with pre-training. What does it teach, if not facts?**

The shape of answering: a question comes, then an answer, then stop.

**What problem does RLHF solve that written answers cannot?**

Qualities like helpful, honest and safe cannot be written as one right answer, but people can pick the better of two.

**Which part of the recipe changes between the three stages?**

The feedback: the text itself, then a person's written answer, then a judge's score.

**You want better marketing copy from a model. What do you build first?**

An eval: your best examples and a written rubric for what good looks like.

**Words you now own**

- **Pre-training**: The first, huge stage: self-supervised learning on the web.
- **Base model**: A pre-trained model that only continues text.
- **Supervised fine-tuning**: A short second stage on instruction and ideal-response pairs.
- **RLHF**: Training against a judge that learned which answers people prefer.
- **Eval**: A written, scoreable definition of good for a task.

## In your build

| Interface | Who uses it | How |
| --- | --- | --- |
| [A screen with buttons](https://100x-curriculum.vercel.app/c8/module-2/lecture-02-what-is-an-interface/notes) | A person | Click |
| [An API](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/) | Another machine | Write a precise request |
| A language model | A person | Ask, in plain language |

The third interface picks a likely next token. It is right most of the time, and it is never a database. Building something reliable around it is its own craft, and the eval you wrote is where that starts.
