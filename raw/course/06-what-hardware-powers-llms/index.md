---
title: 6.1 GPUs: the right shape of chip · What hardware runs a language model?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/06-what-hardware-powers-llms/
file: c8/module-2/first-principles/06-what-hardware-powers-llms/index.html
about: Chapter 6 · chips Lesson 1 of 6 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 163
---

# GPUs: the right shape of chip

**Why this matters:** You pay per token, and long chats get slow. This chapter shows where that cost comes from.

One dial multiplies the number coming in and adds the result to a running total. Listening, thinking, the chances at the end: all of it is multiply and add. Two steps for every dial, for every token.

> Caption: Race the two chips.

What you just found

A normal processor (a CPU) is a few brilliant workers who can do anything, one step after another. A **GPU** is thousands of simple workers doing the same step at once. It was built to colour millions of pixels for video games. A language model needs exactly that.

How fast? A model with 8 billion dials needs 2 steps per dial: 16 billion steps for one token. A top GPU does about a thousand trillion steps a second, so that maths takes 16 millionths of a second. Almost free.
