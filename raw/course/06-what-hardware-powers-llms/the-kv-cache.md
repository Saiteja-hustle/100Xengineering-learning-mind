---
title: 6.4 The KV cache · What hardware runs a language model?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/06-what-hardware-powers-llms/the-kv-cache
file: c8/module-2/first-principles/06-what-hardware-powers-llms/the-kv-cache.html
about: Chapter 6 · chips Lesson 4 of 6 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 98
---

# The KV cache

Each new token listens to every token before it, using their labels and messages. Remaking those for the whole chat at every new token would be wasted work, so the chip keeps them. That stored copy is the **KV cache**: K and V for key and value, the label and the message. A cache is any copy kept to save work.

It is Principle 4 again: faster reading means a second copy. The price is memory, and it grows with every token of the chat. That is one reason chats have a length limit.
