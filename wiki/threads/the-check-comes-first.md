---
title: The check comes first
summary: Writing the check before the run: Verifier's Law, golden dataset (L1), Verifier's Rule (L9), golden pair (L10, L11), eval (PS2), golden set (L14).
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# The check comes first

One habit, many names: write down what a right answer looks like, then run. "Ask this every time: how do I verify whether this output is correct? No answer, no build." [Lecture 1 notes, 12](../../raw/lectures/lecture-01-notes.md#12-the-three-boxes-the-next-eight-weeks)

## Week 0 and Lecture 1: the verifier and the golden dataset

- Workshop: cohort zero's bar was set first, 60%; nine of ten presented a credible demo. [Workshop notes, 10](../../raw/practice/what-to-build-idea-to-app-notes.md#10-cohort-zero-10-people-rs-21000-21-days)
- Aarav's manual MVP plan has "Success criteria, fixed before Day 1". [Aarav example, 04](../../raw/practice/what-to-build-aarav-example.md#success-criteria-fixed-before-day-1)
- The Verifier's Law: "if you cannot write the verifier, you cannot build the system, and you cannot claim the capability." [Lecture 1 notes, 05](../../raw/lectures/lecture-01-notes.md#05-what-was-actually-missing)
- The verify game: ideal input and output pairs, written down, are the golden dataset. [Lecture 1 notes, 09](../../raw/lectures/lecture-01-notes.md#09-the-verify-game-round-one-an-app-that-adds-two-numbers)
- Homework: three golden pairs by hand, one you would reject, then the stranger test. [Lecture 1 notes, 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)

## Lectures 3 and 5: golden pairs and a threshold (code track)

- "Ten golden pairs before one line of code": 10 to 20 to start. [Lecture 3 notes, 05](../../raw/lectures/lecture-03-notes.md#05-ten-golden-pairs-before-one-line-of-code)
- "A good output clears a number you wrote down before you built anything." [Lecture 3 notes, 06](../../raw/lectures/lecture-03-notes.md#06-the-verifier-is-a-threshold-worked-in-minutes)
- Test-driven development, "written in English": the test before the software. [Lecture 3 notes, 07](../../raw/lectures/lecture-03-notes.md#07-test-driven-development-written-in-english)
- The Lecture 3 practice set also says "Predict before you run." [Lecture 3 practice set, 04](../../raw/practice/lecture-03-practice-set.md#04-rules-of-the-build)
- Lecture 5: run your golden input, compare with your golden output, change the prompt once. [Lecture 5 practice set, 02](../../raw/practice/lecture-05-practice-set.md#02-the-five-steps-0-of-5-ready)

## Lecture 9: the Verifier's Rule

- "The ease of training AI on a task is proportional to how verifiable the task is." [Lecture 9 notes, 09](../../raw/lectures/lecture-09-notes.md#09-the-verifiers-rule-revisited)
- Can a machine learn judgment? "Verifier first, data second." [Lecture 9 notes, 08](../../raw/lectures/lecture-09-notes.md#08-can-a-machine-learn-judgment)
- Practice set 1: a verifier for every atomic task. [Practice set 1, 02](../../raw/practice/lecture-09-practice-set.md#02-fill-the-sheet-0-of-5-ready)

## Lectures 10 and 11: the golden pair

- Golden pair: ideal input and ideal output, one golden dataset entry; the gap to the actual output names the cause. [Lecture 10 notes, 06](../../raw/lectures/lecture-10-notes.md#06-diagnose-with-a-golden-pair)
- Practice set 1, step 04: "Write its golden pair first". [Practice set 1, 04](../../raw/practice/lecture-09-practice-set.md#04-after-lecture-10-test-one-task-0-of-2-ready)
- Office hour, 3 Nov: "The golden pair, written before the run". [Office hour, 02](../../raw/practice/lecture-10-office-hour.md#02-it-is-the-sheet-you-are-filling)
- Lecture 11: "the golden pair is ready before any model runs": the kettle, 4,980. [Lecture 11 notes, 04](../../raw/lectures/lecture-11-notes.md#04-the-sheet-and-its-one-rule)
- Lecture 11: write the expected record first; the verifier is "The expected record, written before the run". [Lecture 11 notes, 10](../../raw/lectures/lecture-11-notes.md#10-verify-the-record-not-the-sentence), [Lecture 11 notes, 13](../../raw/lectures/lecture-11-notes.md#13-tomorrow-lecture-12)

## Practice set 2: the eval

- For your tested task: the decision, the inputs, the hard lines, what a 1 and a 5 look like, who grades. [Practice set 2](../../raw/practice/practice-set-2-write-the-eval.md)
- Course lesson 7.6 calls a written rubric an eval. [Lesson 7.6](../../raw/course/07-guesser-to-assistant/write-the-check-yourself.md)

## Lectures 11 and 12: tests before the run

- Tool Bench: "Before writing a word, mark what each question should do." [Tool Bench notes, 04](../../raw/lectures/lecture-11-bench-notes.md#04-write-the-tool-card-against-tests)
- The sheet: Lecture 11 learners "mark the tests before the run"; Lecture 12's done equals includes "the verifier written before the run". [Code sheet, Lecture 11](../../raw/sheet/code-track.md#fri-13-nov-2026--11-tool-calling-and-mcp), [Code sheet, Lecture 12](../../raw/sheet/code-track.md#sat-14-nov-2026--12-building-with-tool-calling-and-mcp)
- Practice set 3: test the card; hand in the five-question table. [Practice set 3](../../raw/practice/lecture-12-practice-set.md#05-submit-it)

## Hackathon

- Eval Co-pilot: "Grade three pairs by hand first." [Eval Co-pilot brief](../../raw/practice/hackathon-eval-copilot.md#ai-decides)

## Lecture 14: the golden set

- Ten golden pairs; count how often the right passage lands in the top 3: recall at 3. "Know the right answers first." [Lecture 14 notes, 03](../../raw/lectures/lecture-14-notes.md#03-count-the-shared-words)
- "The golden set comes first." [Lecture 14 notes, 04](../../raw/lectures/lecture-14-notes.md#04-make-rare-words-count-more)

See also: [Verifier's Law](../concepts/verifiers-law.md), [Verifier's Rule](../concepts/verifiers-rule.md), [Golden dataset](../concepts/golden-dataset.md), [Golden pair](../concepts/golden-pair.md), [Golden set](../concepts/golden-set.md), [Scoreboards](scoreboards.md)
