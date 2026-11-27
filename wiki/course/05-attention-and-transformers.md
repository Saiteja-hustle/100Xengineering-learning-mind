---
title: Chapter 5: What are attention and transformers?
summary: Course chapter 5 (attention, 7 lessons, about 16 min): embeddings, vectors, attention (query, key, value), heads, layers, transformer, why long prompts cost more, Principle 10.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Chapter 5: What are attention and transformers?

Chapter 5 of From Sand to Language Models, "attention": 7 lessons, about 16 min. [Course page, The course](../../raw/course/index.md#the-course)

It answers: a count table only saw the last token; a model reads all five and knows that "capital" and "France" matter. How? [Course page, The course](../../raw/course/index.md#the-course)

A model can only use what is in your prompt. This chapter shows why, and why long prompts cost more. [5.1](../../raw/course/05-attention-and-transformers/index.md)

## The lessons, in order

- [5.1 Embeddings: a map of words](../../raw/course/05-attention-and-transformers/index.md): rate every token on scales, and it becomes a spot on a map. Nobody writes the ratings: the mistakes drew the map. A token's list of numbers is its embedding.
- [5.2 One word, two meanings](../../raw/course/05-attention-and-transformers/one-word-two-meanings.md): each token gets its spot alone, which breaks on a word like "bank". So each token needs a way to look at the others and move its spot.
- [5.3 Attention: every token asks a question](../../raw/course/05-attention-and-transformers/every-token-asks-a-question.md): each token makes a question, a label and a message. Ask, match, share, collect. Engineers call them query, key and value. Each token reads only the tokens before it.
- [5.4 Layers: listen, then think](../../raw/course/05-attention-and-transformers/listen-then-think.md): after listening, each token thinks on its own. Listen, then think, is one layer. About two of every three dials sit in the thinking blocks.
- [5.5 The transformer: many questions, many layers](../../raw/course/05-attention-and-transformers/the-transformer.md): many questions side by side (heads; GPT-3 runs 96), a position stamp for order, layers stacked (GPT-3 stacks 96). That stack is a transformer, the T in GPT.
- [5.5, Principle 10](../../raw/course/05-attention-and-transformers/the-transformer.md): Meaning comes from company. Every token listens to the ones before it, and becomes what it hears.
- [5.6 Why long prompts cost more](../../raw/course/05-attention-and-transformers/the-bill.md): a 1,000-token prompt makes about half a million pairs. Double the text and the pairs grow four times.
- [5.7 Check yourself](../../raw/course/05-attention-and-transformers/check-yourself.md): questions on the chapter. If a fact is not in the context window, nothing can pay attention to it.

## Words it names

- Embedding: a token's list of numbers: its spot on the map of meaning. [5.7](../../raw/course/05-attention-and-transformers/check-yourself.md)
- Vector: a list of numbers. [5.7](../../raw/course/05-attention-and-transformers/check-yourself.md)
- Attention: each token matches its question against earlier tokens' labels and blends their messages. [5.7](../../raw/course/05-attention-and-transformers/check-yourself.md)
- Query, key, value: question, label, message. [5.7](../../raw/course/05-attention-and-transformers/check-yourself.md)
- Head: one of many questions asked side by side. [5.7](../../raw/course/05-attention-and-transformers/check-yourself.md)
- Layer: one round of listen, then think. [5.7](../../raw/course/05-attention-and-transformers/check-yourself.md)
- Transformer: a stack of such layers. [5.7](../../raw/course/05-attention-and-transformers/check-yourself.md)

See also: [About the course](about-the-course.md), [Chapter 4](04-what-is-learning.md), [Chapter 6](06-what-hardware-powers-llms.md)
