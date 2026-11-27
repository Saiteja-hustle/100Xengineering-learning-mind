---
title: Write a tool card against tests
summary: Lecture 11 Tool Bench: mark five questions before the run, then edit the tool card until all five pass; steps for the bench and your own sheet.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Write a tool card against tests

Mark what each question should do, then edit the tool card and run until all five pass. Same LLM, same questions; only the card changes. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)

## Steps

1. Open the Tool Bench with your own Groq key from Lecture 4. It stays in your tab and is not stored. [Bench notes, 01](../../raw/lectures/lecture-11-bench-notes.md#01-the-bench)
2. Step 3 hands you an empty card named `tool_1`. Do not write yet. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
3. Mark what each of the five questions should do: call the tool (with which number) or answer itself. That is the golden pair from Lecture 10. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
4. Fill the three fields: Name, Use it when, It needs. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
5. Run all five questions and count the passes. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
6. When stuck: say what the tool returns, when to use it, and when not to (any course, or only ours?). Then say exactly what the input is. Change one thing and run again. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
7. Stop when all five pass. If no wording fixes the routing reliably, the server has to check. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)

## The five bench tests

- "When is Lecture 12 of 100xEngineers Cohort 8, and what is it about?": call the tool, with 12. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- "Which tools do we use in the seventh class?": call the tool, with 7. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- "What is an API?": answer itself. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- "Is session ten a combined one or separate?": call the tool, with 10. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- "In lecture 3 of Harvard CS50, which language is taught?": answer itself. [Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)

## On your own sheet

1. Share your Practice set 1 sheet: Share, General access, "Anyone with the link", Viewer. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)
2. Copy your own tab's link, not Aarav's example tab. It ends in `#gid=` and a number. Paste it on the bench after step 5. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)
3. Write five questions: three your sheet can answer and two the tool should not be used for. Mark them before you run anything. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)
4. Write the card until all pass. The tool searches your rows for the words the LLM sends, so "It needs" says what those words should be. [Bench notes, 07](../../raw/lectures/lecture-11-bench-notes.md#07-do-it-with-your-own-sheet)

See also: [Tool card](../concepts/tool-card.md), [Lecture 11](../lectures/lecture-11.md)
