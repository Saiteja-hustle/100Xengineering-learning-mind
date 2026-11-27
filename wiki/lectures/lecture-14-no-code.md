---
title: Lecture 14, no-code track: Building RAG apps
summary: Lecture 14, no-code track (Sat 21 Nov 2026): the Retrieval Bench's seven stations, an HR helper with six documents, chunks with overlap, metadata and filters; a car manual app with Antigravity, Supabase pgvector and Groq.
updated: 2026-11-27
written_by: Claude (Fable 5.2)
approved_by:
---

# Lecture 14, no-code track: Building RAG apps

Lecture 14, "Building RAG apps", was on Sat 21 Nov 2026, a separate practical. [Sheet, no-code track](../../raw/sheet/no-code-track.md#sat-21-nov-2026--14-building-rag-apps)

The room walked the Retrieval Bench, moved from one demo answer to a company's documents, then built an app that answers from a car manual. [Notes](../../raw/lectures/lecture-14-notes-no-code.md#from-one-right-answer-to-a-dependable-app)

## What happened, in order

- Small data, and the bill is fine: paste it in. Live data: a plain tool call fits better. Large or private documents: this is where RAG pays for itself. [Notes, 01](../../raw/lectures/lecture-14-notes-no-code.md#01-is-rag-only-for-big-data)
- Seven stations on the Retrieval Bench. At station 6 the closest chunk did not hold the answer; the LLM answered anyway, and was marked wrong. [Notes, 02](../../raw/lectures/lecture-14-notes-no-code.md#02-seven-stations-on-the-retrieval-bench)
- A demo tests one document, one question, one answer. The running example, an HR helper, holds six documents. Four goals: accuracy, efficiency, cost and reliability. [Notes, 03](../../raw/lectures/lecture-14-notes-no-code.md#03-a-demo-is-one-question)
- One request splits into six stages; stage 3, the search, is the place to look first. "Before you change the LLM, read what was retrieved." [Notes, 04](../../raw/lectures/lecture-14-notes-no-code.md#04-follow-one-question-through-the-app)
- Uploading a new file does not retire the old one: mark the previous version inactive. Keep two dates for every document: the day it was uploaded and the day it takes effect. [Notes, 05](../../raw/lectures/lecture-14-notes-no-code.md#05-two-versions-of-one-policy)
- Cut where the meaning ends. A rule, its condition and its exception stay together. [Notes, 06](../../raw/lectures/lecture-14-notes-no-code.md#06-cut-chunks-where-the-meaning-ends)
- Label the document and the chunk, then filter by topic, by version and by access before the search ranks anything. A prompt line protects nothing: the database or the app has to enforce access. [Notes, 07](../../raw/lectures/lecture-14-notes-no-code.md#07-label-the-document-label-the-chunk)
- You pay for tokens in and tokens out. Run your test questions once for a baseline, change one setting, run the same questions, and compare. [Notes, 08](../../raw/lectures/lecture-14-notes-no-code.md#08-count-what-you-pay-for)
- The car manual app: every step was a prompt in Antigravity. Ask for the plan, approve it, ask for pgvector, give it the manual, connect Supabase and Groq, load the document, build the question and answer page. [Notes, 09](../../raw/lectures/lecture-14-notes-no-code.md#09-build-it-a-car-manual-you-can-question)

## Numbers to remember

- The bench data: 183 chunks of up to 170 words. An embedding is a list of 384 numbers. The server hands the LLM the top 3. [Notes, 02](../../raw/lectures/lecture-14-notes-no-code.md#02-seven-stations-on-the-retrieval-bench)
- Pasting everything was refused: about 30,000 tokens asked for, and a free Groq key takes 8,000 a minute. [Notes, 02](../../raw/lectures/lecture-14-notes-no-code.md#02-seven-stations-on-the-retrieval-bench)
- The search returns 20 chunks, and only 3 helped. The other 17 take up tokens. [Notes, 04](../../raw/lectures/lecture-14-notes-no-code.md#04-follow-one-question-through-the-app)
- Chunk sizes to start from: 200 tokens with 20 repeated, 500 with 50, 1,000 with 100. [Notes, 06](../../raw/lectures/lecture-14-notes-no-code.md#06-cut-chunks-where-the-meaning-ends)
- The car manual runs to 154 pages. A plan takes 5 to 10 minutes. [Notes, 09](../../raw/lectures/lecture-14-notes-no-code.md#09-build-it-a-car-manual-you-can-question)
- The build guide has five prompts, printed in the notes: create the project, connect the services, load the manual automatically, build the question and answer flow, test before you trust it. The guide and the manual are on the LMS, under Week 7, RAG resources. [Notes, 09](../../raw/lectures/lecture-14-notes-no-code.md#09-build-it-a-car-manual-you-can-question)

## Words it introduced

- Citation: "Where an answer came from: the document, and the page or section." [Notes, 09](../../raw/lectures/lecture-14-notes-no-code.md#09-build-it-a-car-manual-you-can-question)
- Overlap: "The few tokens repeated from one chunk into the next." [Notes, 09](../../raw/lectures/lecture-14-notes-no-code.md#09-build-it-a-car-manual-you-can-question)
- Metadata: "The labels on a document or a chunk: category, version, dates, who may read it." [Notes, 09](../../raw/lectures/lecture-14-notes-no-code.md#09-build-it-a-car-manual-you-can-question)
- Cache: "A stored answer to a question people ask often." [Notes, 09](../../raw/lectures/lecture-14-notes-no-code.md#09-build-it-a-car-manual-you-can-question)
- pgvector: "An add-on for Postgres that stores embeddings and finds the closest ones." [Notes, 09](../../raw/lectures/lecture-14-notes-no-code.md#09-build-it-a-car-manual-you-can-question)

## After the lecture

- Finish the car manual app first. Then run the same steps on documents of your own. [Notes, 10](../../raw/lectures/lecture-14-notes-no-code.md#10-your-turn-your-own-documents)
- Write a few questions whose answers you know. For each one, check the answer and check that the cited source really says it. [Notes, 10](../../raw/lectures/lecture-14-notes-no-code.md#10-your-turn-your-own-documents)

## Pages

- Notes, no-code track: https://100x-curriculum.vercel.app/c8/module-2/lecture-14-building-rag-apps/notes-no-code [Notes](../../raw/lectures/lecture-14-notes-no-code.md#from-one-right-answer-to-a-dependable-app)

See also: [Lecture 14, code track](lecture-14.md), [Lecture 13](lecture-13.md), [Retrieval augmented generation](../concepts/retrieval-augmented-generation.md), [Chunk](../concepts/chunk.md), [Embedding](../concepts/embedding.md), [Label](../concepts/label.md), [Vector database](../concepts/vector-database.md)
