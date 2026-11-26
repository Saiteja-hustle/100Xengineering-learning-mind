---
title: 6.6 Check yourself · What hardware runs a language model?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/06-what-hardware-powers-llms/check-yourself
file: c8/module-2/first-principles/06-what-hardware-powers-llms/check-yourself.html
about: Chapter 6 · chips Lesson 6 of 6 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 259
---

# Check yourself

Answer each one in your head, then open it.

**For an 8-billion-dial model, which takes longer: the maths or moving the dials?**

Moving the dials, by about three hundred times: 5 thousandths of a second against 16 millionths.

**Why is a GPU a better shape than a CPU for this work?**

The work is billions of copies of one small step, and a GPU has thousands of simple workers doing that step at once.

**Which earlier principle is the KV cache an example of, and what does it cost?**

Principle 4: faster reading means a second copy. The copy takes memory that grows with the chat.

**How can a lab predict a model's quality before training it?**

Train small models, plot their loss against the computing spent, and extend the line.

**Words you now own**

- **GPU**: A chip with thousands of simple workers doing the same multiply and add at once.
- **Batching**: Serving many people's tokens with one trip of the dials.
- **KV cache**: A stored copy of earlier tokens' labels and messages.
- **Quantization**: Storing each dial in fewer bits.
- **Scaling laws**: The line through small models' results that predicts a big one.

## In your build

- Long chats get slower and hit a limit because the KV cache grows with every token.
- A model that runs on a laptop is usually a quantized one: smaller, slightly rougher dials.
- You pay per token because every token costs a trip of the dials. Shorter prompts and answers cost less.
