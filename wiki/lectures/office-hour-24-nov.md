---
title: Office hour, Tue 24 Nov 2026: Your RAG app, part by part.
summary: Office hour (Tue 24 Nov 2026, after Lecture 14, both tracks): chunk size, when RAG is the wrong tool, what Groq, gte-small, Supabase and pgvector each do, why build the app, and why an off-topic question still got sources (top-k, guardrail).
updated: 2026-11-27
written_by: Claude (Fable 5.2)
approved_by: Siddhant, 2026-11-27
---

# Office hour, Tue 24 Nov 2026: Your RAG app, part by part.

This office hour took the room's doubts about the RAG app: what each part does, why build it at all, and why an off-topic question still came back with sources. The app answers questions about a Porsche manual and cites the pages. [Office hour](../../raw/practice/lecture-14-office-hour.md#your-rag-app-part-by-part)

## What was asked and answered, in order

- How did the app cut the manual? The practical's prompt asks for cuts by meaning. To see what your own build did, ask the coding tool that wrote it. "There is no rule of thumb for chunks. Test on a document you know." [Office hour, 01](../../raw/practice/lecture-14-office-hour.md#01-how-did-it-cut-my-manual)
- Is RAG right for simplifying research papers? RAG simplifies nothing. A paper is 50 or 100 pages at most, which fits inside the context window, so there is nothing to search for. [Office hour, 02](../../raw/practice/lecture-14-office-hour.md#02-is-rag-right-for-my-research-papers)
- A learner guessed that RAG is a method and a second brain is a system. The instructor did not rule on it: hold the guess until Lecture 15. [Office hour, 03](../../raw/practice/lecture-14-office-hour.md#03-a-method-or-a-system)
- Groq serves the LLM, and is not Grok. gte-small turns text into numbers and has nothing to do with Groq. Supabase stores them: pgvector is an extension you switch on inside Postgres, not a second database. [Office hour, 04](../../raw/practice/lecture-14-office-hour.md#04-what-each-part-does)
- pgvector does not do the chunking: it stores and it searches. Ollama runs open LLMs on your own machine, without Groq. [Office hour, 04](../../raw/practice/lecture-14-office-hour.md#04-what-each-part-does)
- Why build the app when today's LLMs can read a document of about 1,400 to 1,500 pages? "The LLM can be swapped. The storing and the finding stay yours." [Office hour, 05](../../raw/practice/lecture-14-office-hour.md#05-why-build-it-at-all)
- "Where is the best biryani?" still got sources. The search returns a set number of chunks, called top-k, even when none is close. The fix is a rule in the instruction, called a guardrail: answer only questions about the manual. [Office hour, 06](../../raw/practice/lecture-14-office-hour.md#06-best-biryani-with-sources)
- A right answer buried in too much text has three fixes: lower top-k, add one more step, sharpen the question first. [Office hour, 06](../../raw/practice/lecture-14-office-hour.md#06-best-biryani-with-sources)

## After the office hour

- Build the Porsche app and run the test questions shared with the practical. [Office hour, 07](../../raw/practice/lecture-14-office-hour.md#07-before-lecture-15)
- Bring the guess from section 03: Lecture 15 starts from the search you built and asks what search still cannot find. [Office hour, 07](../../raw/practice/lecture-14-office-hour.md#07-before-lecture-15)

## Pages

- Office hour recap: https://100x-curriculum.vercel.app/c8/module-2/lecture-14-building-rag-apps/office-hour [source](../../raw/practice/lecture-14-office-hour.md)

See also: [Lecture 14](lecture-14.md), [Lecture 13](lecture-13.md), [Retrieval-augmented generation](../concepts/retrieval-augmented-generation.md), [Chunk](../concepts/chunk.md), [Embedding](../concepts/embedding.md), [Vector database](../concepts/vector-database.md), [PostgreSQL](../concepts/postgresql.md)
