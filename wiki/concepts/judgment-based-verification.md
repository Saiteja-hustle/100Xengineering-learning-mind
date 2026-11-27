---
title: Judgment-based verification
summary: Lecture 1: verifying by judgment, not a rule; the Rolls-Royce refund case; probabilistic systems, weeks 4 to 8; contrast with rule-based.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Judgment-based verification

"Writable and handable, but the output may vary for the same input." Lecture 1. Its opposite, rule-based verification, is "Same input, same output, checkable by anyone who can read the rule." [Lecture 1 notes, 14](../../raw/lectures/lecture-01-notes.md#14-what-to-do-next)

## How Lecture 1 got there

- Round two, the exam (pass mark 33 percent, score 80 percent), was a rule-based verifier. [Lecture 1 notes, 10](../../raw/lectures/lecture-01-notes.md#10-round-two-has-someone-cleared-the-high-school-exam)
- Round three: should a Rolls-Royce customer get a refund? About 7.5 crore in India, close to a million dollars. Output yes or no. [Lecture 1 notes, 11](../../raw/lectures/lecture-01-notes.md#11-round-three-a-million-dollar-refund)
- A learner's rule: if the cost of issues within warranty Y exceeds the car's cost X, refund. [Lecture 1 notes, 11](../../raw/lectures/lecture-01-notes.md#11-round-three-a-million-dollar-refund)
- The counter: the comparison is trivial; getting the numbers is the work. Shipped as written, the rule can be gamed. [Lecture 1 notes, 11](../../raw/lectures/lecture-01-notes.md#11-round-three-a-million-dollar-refund)
- So ask a support executive who has done refunds for ten years and answers for mistakes whether the story smells right. [Lecture 1 notes, 11](../../raw/lectures/lecture-01-notes.md#11-round-three-a-million-dollar-refund)
- Judgment has two sources: a human, or an artificial one. Some transfers to a model once written down, as Ogilvy's did. Some does not. [Lecture 1 notes, 11](../../raw/lectures/lecture-01-notes.md#11-round-three-a-million-dollar-refund)

## Where it sits in the course

- By a rule: deterministic, weeks 1 to 4. By judgment: probabilistic, weeks 4 to 8. By nothing yet: human in the loop, the last 4 weeks. [Lecture 1 notes, 12](../../raw/lectures/lecture-01-notes.md#12-the-three-boxes-the-next-eight-weeks)
- Judgment verifiers are built as prompts and eval criteria in the LLM deep dive. [Lecture 1 notes, 12](../../raw/lectures/lecture-01-notes.md#12-the-three-boxes-the-next-eight-weeks)
- Build a deterministic MVP first: you control everything there, while nobody controls a probabilistic output, only its distribution. [Lecture 1 notes, 13](../../raw/lectures/lecture-01-notes.md#13-from-the-qa)

## How Lecture 9 used it

- Lecture 9 calls it verification by judgment: the check needs experience, like a refund decision or a pricing strategy. [Lecture 9 notes, 13](../../raw/lectures/lecture-09-notes.md#13-from-the-chat-and-where-this-goes)
- "When will I get a job?" has no rule, yet a mentor who has watched many students can estimate it. [Lecture 9 notes, 07](../../raw/lectures/lecture-09-notes.md#07-where-rules-run-out)
- When the check needs judgment, a probabilistic system belongs in the design. [Lecture 9 notes, 07](../../raw/lectures/lecture-09-notes.md#07-where-rules-run-out)
- Aarav's pricing research is verified by judgment and outcome: his manager checks it at appraisal, and cost saved shows in the P&L between Q3 and Q4. [Lecture 9 notes, 10](../../raw/lectures/lecture-09-notes.md#10-aaravs-monday-task-by-task)
- A machine can learn that judgment only with a verifier first and data second. [Lecture 9 notes, 08](../../raw/lectures/lecture-09-notes.md#08-can-a-machine-learn-judgment)

See also: [Verifier](verifier.md), [The Verifier's Law](verifiers-law.md), [Lecture 1](../lectures/lecture-01.md), [Lecture 9](../lectures/lecture-09.md), [Verification by rule](verification-by-rule.md)
