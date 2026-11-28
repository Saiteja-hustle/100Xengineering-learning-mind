# eval/

Questions with known answers, and the brain's score on them. The questions were written before the first wiki page, so the brain is scored from its first version.

- `questions.json`: the 17 questions, the known answers, and the rule that marks each one
- `score.py`: the marking rules. No LLM marks anything
- `run.py`: asks the questions three ways (the LLM alone, search, the brain) and writes `scores.md`. The LLM is Claude, run through Claude Code on a Claude subscription, a fresh session per question with no tools of its own
- `passages.json`: what search found for each question, kept so the run can be repeated
- `runs/`: every answer the LLM gave. `runs/groq-free-tier/` holds the first attempt on GPT-OSS 120B: the free tier's 200,000 tokens a day ran out before the brain's run finished, so it is kept as a record and not used in the table
- `scores.md`: the table

## Read the table with this in mind

The pages in `wiki/threads/` were written after the questions, on the same topics. So the "across lectures" row shows what writing a page does. It is not a surprise test. The fair test is new questions taken from what learners really ask, added here before anyone fixes the wiki for them.

Marks corrected on 28 Nov 2026, after every mark on the Lecture 16 bench was read by hand: the known answer for S4 now follows `wiki/threads/the-track-question.md` (Lecture 11 recapped the scores, Lecture 12 used a tool), an answer that says Lecture 11 reran it is wrong, "the first lecture" counts for A, "still looks open" (T1) and "still ahead" (T2) are wrong, and "can't give" counts as saying it does not know. The totals did not change.
