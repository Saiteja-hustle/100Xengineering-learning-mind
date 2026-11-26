---
title: 3.1 The journal: saving two changes safely · Can you trust a machine?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/03-can-you-trust-a-machine/
file: c8/module-2/first-principles/03-can-you-trust-a-machine/index.html
about: Chapter 3 · trust Lesson 1 of 6 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 138
---

# The journal: saving two changes safely

**Why this matters:** When your app tells someone "saved", this chapter is what makes that true.

A user upgrades to a paid plan. That is two writes: take the credits, raise the plan.

> Caption: Break the upgrade. Then write the journal first and try to break it again.

What you just found

Rows are spread across the disk, so a power cut halfway leaves some changed and some not, and nothing says which. So write one line in a journal first, then change the rows. After a crash a journal line is either whole (finish what it says) or visibly torn (throw it away). Accountants have always worked this way. A database calls its journal the **write-ahead log**.

> Principle 5Record the change in one place before changing anything else.
