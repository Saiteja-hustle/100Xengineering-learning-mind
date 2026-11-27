# eval/

Questions with known answers, and the brain's score on them. The questions were written before the first wiki page, so the brain is scored from its first version.

- `questions.json`: the 17 questions, the known answers, and the rule that marks each one
- `score.py`: the marking rules. No LLM marks anything
- `run.py`: asks the questions three ways (the LLM alone, search, the brain) and writes `scores.md`
- `passages.json`: what search found for each question, kept so the run can be repeated
- `runs/`: every answer the LLM gave
- `scores.md`: the table
