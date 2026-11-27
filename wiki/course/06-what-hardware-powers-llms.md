---
title: Chapter 6: What hardware runs a language model?
summary: Course chapter 6 (chips, 6 lessons, about 16 min): GPUs, moving dials is the cost, batching, quantization, KV cache, scaling laws, Principle 11.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Chapter 6: What hardware runs a language model?

Chapter 6 of From Sand to Language Models, "chips": 6 lessons, about 16 min. [Course page, The course](../../raw/course/index.md#the-course)

It answers: what does the chip spend its time on, and what does a model cost to make? [Course page, The course](../../raw/course/index.md#the-course)

You pay per token, and long chats get slow. This chapter shows where that cost comes from. [6.1](../../raw/course/06-what-hardware-powers-llms/index.md)

## The lessons, in order

- [6.1 GPUs: the right shape of chip](../../raw/course/06-what-hardware-powers-llms/index.md): all of it is multiply and add. A CPU is a few brilliant workers; a GPU is thousands of simple workers doing the same step at once. For 8 billion dials, the maths for one token takes 16 millionths of a second.
- [6.2 What does the chip wait for?](../../raw/course/06-what-hardware-powers-llms/what-does-the-chip-wait-for.md): 8 billion dials × 2 bytes = 16 gigabytes carried for every token. At about 3 terabytes a second that takes about 5 thousandths of a second, some 300 times longer than the maths.
- [6.2, Principle 11](../../raw/course/06-what-hardware-powers-llms/what-does-the-chip-wait-for.md): The maths is cheap. Moving the numbers is the cost.
- [6.3 Batching and quantization](../../raw/course/06-what-hardware-powers-llms/make-every-trip-count.md): batching makes one trip of the dials serve hundreds of people's tokens; quantization holds each dial in 8 bits, not 16, at the cost of slightly rougher dials.
- [6.4 The KV cache](../../raw/course/06-what-hardware-powers-llms/the-kv-cache.md): the chip keeps earlier tokens' labels and messages instead of remaking them. It is Principle 4 again. The price is memory that grows with every token: one reason chats have a length limit.
- [6.5 Scaling laws: know before you spend](../../raw/course/06-what-hardware-powers-llms/know-before-you-spend.md): training costs about 6 steps per dial per token. Llama 3, about 400 billion dials, read 15 trillion tokens on 16,000 GPUs. Train small models first and a straight line predicts the big one.
- [6.5](../../raw/course/06-what-hardware-powers-llms/know-before-you-spend.md): the line also says how to spend: grow the dials and the reading together, about twenty tokens for every dial.
- [6.6 Check yourself](../../raw/course/06-what-hardware-powers-llms/check-yourself.md): questions on the chapter. A model that runs on a laptop is usually a quantized one.

## Words it names

- GPU: a chip with thousands of simple workers doing the same multiply and add at once. [6.6](../../raw/course/06-what-hardware-powers-llms/check-yourself.md)
- Batching: serving many people's tokens with one trip of the dials. [6.6](../../raw/course/06-what-hardware-powers-llms/check-yourself.md)
- KV cache: a stored copy of earlier tokens' labels and messages. [6.6](../../raw/course/06-what-hardware-powers-llms/check-yourself.md)
- Quantization: storing each dial in fewer bits. [6.6](../../raw/course/06-what-hardware-powers-llms/check-yourself.md)
- Scaling laws: the line through small models' results that predicts a big one. [6.6](../../raw/course/06-what-hardware-powers-llms/check-yourself.md)

See also: [About the course](about-the-course.md), [Chapter 5](05-attention-and-transformers.md), [Chapter 7](07-guesser-to-assistant.md)
