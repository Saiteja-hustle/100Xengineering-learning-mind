---
title: Curriculum sheet, no code track
page: https://docs.google.com/spreadsheets/d/1Kg6T-dJWaYx_JCPiRk3u0nBuAQcsCVRDPj1NFKP4WzM/
taken: 2026-11-27
words: 1804
---

# Curriculum sheet: no code track

One section per row of the sheet. The sheet is the authority for dates and titles.

## Sat 19 Sep 2026 · 1. Orientation and State of AI 2026

- Type: combined theory
- Tools: None
- Arc: Arc 1: Interfaces

## Fri 25 Sep 2026 · 2. What is an interface; UI as the first interface

- Type: combined theory
- Tools: None
- Arc: Arc 1: Interfaces
- Students can:
    - Understand First principles of building AI Systems.
    - Learn ⁠⁠how to turn your manual MVP's input, process, and output into an AI system
    - Learn the anatomy of a full stack system: frontend, backend, UI,API, LLM, database.
    - Break the tracker you published last week, map every component inside it, and find out exactly why it breaks without them.
- Status: Planned

## Sat 26 Sep 2026 · 3. PRD to UI design to frontend app

- Type: separate practical
- Tools: Google Stitch, Google AI Studio
- Arc: Arc 1: Interfaces
- Students can: Turn a PRD into a designed UI in Stitch and a running frontend in AI Studio.
- Status: Done

## Fri 02 Oct 2026 · Gandhi Jayanti — Holiday

- Type: Holiday

## Sat 03 Oct 2026 · 4. API as the second interface

- Type: combined theory
- Tools: None
- Arc: Arc 1: Interfaces
- Students can: Explain why the frontend cannot store or protect data on its own, and what an API is for.
- Status: Planned
- Learning outcomes:
    - Specify an endpoint’s URL, HTTP method, request, and response.
    - Read JSON responses and diagnose common status codes and authentication errors.
    - Connect to an LLM API.

## Fri 09 Oct 2026 · 5. Building APIs and backend

- Type: separate practical
- Tools: Antigravity
- Arc: Arc 1: Interfaces
- Students can: Move the app into Antigravity, read the agent's plan before approving it, and reject one wrong step.
- Done equals: THE CLIFF: expect a third of the track to stall here.
- Status: Done

## Sat 10 Oct 2026 · 6. Databases and domain modelling

- Type: combined theory
- Tools: Paper exercise
- Arc: Arc 1: Interfaces
- Students can: Model their domain as entities and relationships before any table exists.
- Status: Planned
- Learning outcomes:
    - Distinguish temporary in-memory state from persistent storage.
    - Identify a product’s entities, attributes, and relationships through domain modeling.
    - Use primary keys, foreign keys, and relationship types to design a relational schema.
    - Choose storage based on the data’s structure, keeping large files separate from relational records.

## Fri 16 Oct 2026 · 7. Connect backend to database

- Type: separate practical
- Tools: Antigravity, Supabase
- Arc: Arc 1: Interfaces
- Students can: Connect Supabase, store real data, and show it surviving a refresh.
- Status: Done

## Sat 17 Oct 2026 · 8. End to end MVP build and deploy

- Type: separate practical
- Tools: Antigravity, Supabase, Vercel
- Arc: Arc 1: Interfaces
- Students can: Deploy to Vercel and hand a live URL to a real user who completes one task on it.
- Done equals:
    - ARC 1 DONE EQUALS: a named user who did not build it completes the task on the deployed link.
    - Public moment 1: the live URL in a real user's hands.
- Status: Done

## Sat 17 Oct 2026 · Hackathon (Sat to Tue)

- Type: Hackathon
- Done equals: Ends Tuesday, 20 October 2026, 9:00 PM IST
- Status: Planned

## Thu 22 Oct 2026 · Hackathon results announcement

- Type: Announcement
- Done equals: Hackathon results announced
- Status: Planned

## Fri 23 Oct 2026 · Catch-up week — No lecture

- Type: Catch-up
- Done equals: No lectures Fri 23 and Sat 24 October 2026

## Fri 30 Oct 2026 · 9. LLMs from First Principles

- Type: combined theory
- Tools: None
- Arc: Arc 2: LLM primitives
- Students can: Explain what an LLM can and cannot know, and where its knowledge stops.
- Status: Planned
- Learning outcomes:
    - Explain learning through goals, attempts, errors, and feedback.
    - Distinguish self-supervised learning, supervised fine-tuning, and human preference alignment.
    - Explain next-token prediction and the stages that turn a base language model into an assistant.
    - Recognize why data quality, verifiable examples, and reliable surrounding systems matter when building with LLMs.

## Sat 31 Oct 2026 · 10. Tool calling and MCP

- Type: combined theory
- Tools: None
- Arc: Arc 2: LLM primitives
- Students can: Explain tool calling as the model asking for an action, not taking it.
- Status: Planned
- Learning outcomes:
    - Part 1: Tool Calling and MCP
    - Explain how missing context and model training contribute to hallucinated answers.
    - Distinguish problems solved with supplied context from those requiring live external data.
    - Use an LLM to extract structured inputs from natural-language requests.
    - Design the three-layer tool-calling flow: LLM, backend execution environment, and deterministic tool.
    - Part 2: The Road to MCP
    - Decide when a tool is needed, which tool to select, and when clarification is necessary.
    - Describe tools using names, descriptions, parameter types, and structured schemas.
    - Separate the model’s tool-call decision from the backend’s execution responsibility.
    - Explain how MCP standardizes tool discovery and communication, and when a direct integration is sufficient.

## Fri 06 Nov 2026 · Diwali break — Holiday

- Type: Holiday
- Done equals: No lectures Fri 6 and Sat 7 November 2026

## Fri 13 Nov 2026 · 11. Tool calling and MCP

- Type: combined practical
- Tools: Tool Bench, Groq
- Arc: Arc 2: LLM primitives
- Students can: Write a tool card for the curriculum sheet, mark the tests before the run, and move the card to an MCP server a second app can use.
- Status: Done

## Sat 14 Nov 2026 · 12. Building with tool calling and MCP

- Type: separate practical
- Tools: [TO NAME]
- Arc: Arc 2: LLM primitives
- Students can: Wire one tool through MCP into a working flow, and write the check that proves the tool was called with the right inputs.
- Done equals: ARC 2 DONE EQUALS: a log showing the call, the arguments and the result, plus the verifier written before the run.
- Status: Done

## Fri 20 Nov 2026 · 13. Retrieval-augmented generation

- Type: combined theory
- Tools: None
- Arc: Arc 3: Context
- Students can: Explain why the model cannot answer from their documents by default, and what retrieval changes.
- Status: Planned
- Learning outcomes:
    - Explain retrieval, augmentation, and generation as distinct stages of an application.
    - Diagnose context-window constraints and retrieve only information relevant to the query.
    - Compare indexing, metadata filtering, keyword search, and embedding-based semantic search.
    - Use representative queries and ideal answers to choose a retrieval strategy and evaluate correctness.

## Sat 21 Nov 2026 · 14. Building RAG apps

- Type: separate practical
- Tools: [TO NAME]
- Arc: Arc 3: Context
- Students can: Build a RAG flow over their own documents and show one answer that cites its source chunk.
- Status: Done

## Fri 27 Nov 2026 · 15. LLM memory: building a second brain

- Type: combined practical
- Tools: [TO NAME]
- Arc: Arc 3: Context
- Students can: Build a second brain that answers a question about something told to it a week earlier.
- Done equals: ARC 3 DONE EQUALS: three questions with known answers, scored before and after retrieval.
- Status: Planned
- Learning outcomes:
    - Explain memory as persistent state with policies for writing, retrieval, and resolving contradictions.
    - Identify stale memories, incorrect stored facts, and context pollution.
    - Decide whether memory is needed based on how long facts remain useful and the cost of repeating them.
    - Design a reviewable memory system using authoritative sources, organized files, retrieval, and version history.

## Sat 28 Nov 2026 · 16. Connecting the dots; deriving harness engineering

- Type: combined practical
- Tools: [TO NAME]
- Arc: Arc 4: Harness
- Students can: Draw the control graph of their own system (deterministic, model and human nodes) and explain why the arrangement, not the model, decides reliability.
- Done equals:
    - ARC 4 DONE EQUALS: the diagram, plus one failure reproduced and one node added to catch it.
    - Public moment 2: the end to end harness of their own system.
- Status: Planned
- Learning outcomes:
    - Write a specific, time-bound North Star whose achievement can be independently verified.
    - Identify relevant information sources and filter incoming material against that goal.
    - Combine ingestion, APIs, retrieval, memory, and evaluation into a personal second brain.
    - Distinguish reusable procedural skills from accumulated knowledge and maintain both as the system grows.

## Fri 04 Dec 2026 · 17. Fine-tuning LLMs

- Type: combined theory + practical
- Tools: TBD
- Arc: Arc 5: Model Behavior
- Students can: State when fine-tuning is the wrong answer, and choose between prompt, retrieval and fine-tune for one case.
- Status: Planned
- Learning outcomes:
    - Choose among prompting, examples, RAG, workflow design, and fine-tuning based on the actual performance gap.
    - Recognize when fine-tuning is appropriate for repeated behavior, style, or output structure.
    - Explain pre-training, supervised fine-tuning, and preference alignment, including RLHF and DPO.
    - Compare full fine-tuning, LoRA, and QLoRA in terms of adaptation, compute, memory, and cost.

## Sat 05 Dec 2026 · 18. Data preparation techniques

- Type: combined theory + practical
- Tools: TBD
- Arc: Arc 5: Model Behavior
- Students can: Prepare a small clean dataset and explain what clean means for it.
- Status: Planned
- Learning outcomes:
    - Select instruction, dialogue, domain-specific, or reasoning datasets suited to the intended task.
    - Clean and normalize data, remove duplicates, redact sensitive information, and prevent training–evaluation leakage.
    - Create consistent instruction-input-output or conversation examples with accurate annotations.
    - Improve dataset diversity and edge-case coverage, validate quality, and iterate based on model failures.

## Fri 11 Dec 2026 · 19. Evaluation of LLMs

- Type: combined theory + practical
- Tools: TBD
- Arc: Arc 5: Model Behavior
- Students can: Run an eval with a written rubric, and judge the judge: show one case where the LLM grader was wrong.
- Done equals: ARC 5 DONE EQUALS: an eval sheet with rubric, scores, and the flagged grader error.
- Status: Planned
- Learning outcomes:
    - Define task-specific quality criteria and assemble representative test prompts, ideal outputs, and edge cases.
    - Compare public benchmarks, automated metrics, LLM judges, and human evaluation.
    - Validate automated judgments against human reviews and use clear rubrics or A/B comparisons.
    - Use evaluation failures to improve prompts, training data, and model behavior continuously.
