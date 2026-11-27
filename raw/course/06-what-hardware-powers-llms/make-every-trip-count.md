---
title: 6.3 Batching and quantization · What hardware runs a language model?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/06-what-hardware-powers-llms/make-every-trip-count
file: c8/module-2/first-principles/06-what-hardware-powers-llms/make-every-trip-count.html
about: Chapter 6 · chips Lesson 3 of 6 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 99
---

# Batching and quantization

So every trick here is about carrying the dials fewer times, or carrying less of them.

> Caption: Get one chip above 40,000 tokens a second.

What you just found

| Trick | What it does | What it costs |
| --- | --- | --- |
| **Batching** | One trip of the dials serves hundreds of people's tokens | You need many people using it at once |
| **Quantization** | Holds each dial in 8 bits, not 16, so there is half as much to carry | Slightly rougher dials |
