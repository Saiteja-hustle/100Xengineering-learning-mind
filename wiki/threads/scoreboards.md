---
title: The scoreboards
summary: Scores that moved as things were added around the model: track question 1, 5, 7 of 10; tool card 3, 4 or 5, 5; searches 5, 6, 8.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# The scoreboards

The course kept the model and question, changed one thing around the model, and scored again: "Same model, same question. Only the context changed, and the score stopped short of 10." [Lecture 10 notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)

## Lectures 9 to 11: the track question, out of 10

- The model: GPT-OSS 120B, bare, in the GroqCloud playground. [Lecture 10 notes, 01](../../raw/lectures/lecture-10-notes.md#01-the-test-query)
- No context: 1. The tracks were made up. [Lecture 10 notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)
- A short block on the real tracks: 5. Still JavaScript and Go for Code; Bubble, Webflow, Zapier for No Code. [Lecture 10 notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)
- The full C8 curriculum as CSV text: 7. Still named Zapier, which is not in the CSV. [Lecture 10 notes, 02](../../raw/lectures/lecture-10-notes.md#02-more-context-helps-but-doesnt-cure-it)
- Why it stopped at 7: "Hallucination = missing context + a trained habit of never saying no." [Lecture 10 notes, 04](../../raw/lectures/lecture-10-notes.md#04-trained-never-to-say-no)
- Lecture 9 gave no score; Practice set 1 records "1 out of 10 bare, 5 with the real tracks pasted in." [Practice set 1, 04](../../raw/practice/lecture-09-practice-set.md#04-after-lecture-10-test-one-task-0-of-2-ready)
- Reaching the manual 7 out of 10 with no pasting was the live challenge; almost nobody finished. [Lecture 10 notes, 07](../../raw/lectures/lecture-10-notes.md#07-automating-the-paste-a-data-source-and-a-bridge)
- Lecture 11 repeated the three scores: 1, 5, 7. [Lecture 11 notes, 02](../../raw/lectures/lecture-11-notes.md#02-from-lecture-10-the-llm-fills-gaps)

## Practice sets 1 and 2: your own score

- Practice set 1, step 04: score one task bare, then with context, each out of 10 against your ideal output. [Practice set 1, 04](../../raw/practice/lecture-09-practice-set.md#04-after-lecture-10-test-one-task-0-of-2-ready)
- That score was by feel: "Someone else could give the same reply a 4 where you gave it a 7." [Practice set 2, 01](../../raw/practice/practice-set-2-write-the-eval.md#01-why)
- Practice set 2 re-scores it: hard lines first, then each quality from 1 to 5, beside your old scores. [Practice set 2, 02](../../raw/practice/practice-set-2-write-the-eval.md#02-do-it-0-of-3-ready)

## Lecture 11: the tool card, out of 5

- Five questions, marked first: three should call the tool (with 12, 7 and 10), two should not. [Tool Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- Empty card: 3. "Gets a lecture by number": 4 or 5; it calls the tool for the CS50 question too. [Tool Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- What it returns, when to use it, when not to, and what the number is: 5, every run. [Tool Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)

## Lecture 13: no score

- Without a tool, "Which lecture teaches Verifier's Law?" got a made-up Lecture 12; pasting the sheet still gave Lecture 12. [Lecture 13 notes, 02](../../raw/lectures/lecture-13-notes.md#02-break-it-a-question-with-no-number), [Lecture 13 notes, 03](../../raw/lectures/lecture-13-notes.md#03-three-fixes-from-the-chat)

## Lecture 14: the search, out of 10

- Ten questions, A to J, with known passages: the golden set, scored as recall at 3. [Lecture 14 notes, 03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)
- Shared words: 5 of 10, found A, E, F, G and I. [Lecture 14 notes, 03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)
- Rare words (the core of BM25): 6 of 10. J moved from place 41 to the top 3; B stayed at place 27. [Lecture 14 notes, 04](../../raw/lectures/lecture-14-notes.md#04-make-rare-words-count-more)
- Meaning (gte-small): 8 of 10, found A, B, C, D, E, G, H and I. F fell to place 10, J to place 6. [Lecture 14 notes, 07](../../raw/lectures/lecture-14-notes.md#07-score-by-meaning)
- Level 5 joins both lists. Guess first: 9, 10, or stay at 8? No result is written. [Lecture 14 notes, 09](../../raw/lectures/lecture-14-notes.md#09-finish-levels-5-to-9)

## Elsewhere

- Hackathon, Eval Co-pilot: mark ten golden pairs pass or fail, and store runs to answer "Which cases failed in run 1 and passed in run 2?" [Eval Co-pilot brief](../../raw/practice/hackathon-eval-copilot.md#what-is-worth-storing)
- The sheet plans one for Lecture 15: "three questions with known answers, scored before and after retrieval." [Code sheet, Lecture 15](../../raw/sheet/code-track.md#fri-27-nov-2026--15-llm-memory-building-a-second-brain)

See also: [The check comes first](the-check-comes-first.md), [The track question](the-track-question.md), [Golden set](../concepts/golden-set.md), [Tool card](../concepts/tool-card.md), [Lecture 10](../lectures/lecture-10.md), [Lecture 14](../lectures/lecture-14.md)
