---
title: 3.2 Four promises a database makes · Can you trust a machine?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/03-can-you-trust-a-machine/four-promises
file: c8/module-2/first-principles/03-can-you-trust-a-machine/four-promises.html
about: Chapter 3 · trust Lesson 2 of 6 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 118
---

# Four promises a database makes

The half-done upgrade is one of four ways a save can go wrong. A database promises to handle all four. Together the promises are called **ACID**, after their first letters.

| What goes wrong | The promise | Called |
| --- | --- | --- |
| Power dies between the two writes | All or nothing | Atomicity |
| A typo writes `pr`, not `pro` | No rule is ever broken | Consistency |
| Two people save the same row, and the second silently wins | No one overwrites anyone | Isolation |
| "Saved" was still in the leaky buckets | Done means stored | Durability |
