---
title: 4.11 Check yourself · What is learning?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/04-what-is-learning/check-yourself
file: c8/module-2/first-principles/04-what-is-learning/check-yourself.html
about: Chapter 4 · learning Lesson 11 of 11 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 530
---

# Check yourself

Answer each one in your head, then open it.

**How can a line through house sales price a house that was never sold?**

The line holds the pattern, not the sales. Give it any size and it returns a price.

**Why start from bytes and not a dictionary of words?**

Any text on a chip is already bytes, so every word, even a new one, can be spelled. Nothing is unknown.

**What is the count table's one rule, and why does it lose "Paris"?**

Look up the row for the last token. The last token is "is", and that row mixes every sentence that ever had "is" in it.

**Why not make the table look at the last ten tokens?**

It would need more rows than grains of sand, and almost all would be empty: not found.

**What do the cut-offs between dials add?**

They let the model bend. Scaling alone, however many times, still only draws a straight line.

**Why can a database say "not found" while a language model cannot?**

A database looks a row up. A model calculates a next token from patterns, and there is always a next token.

**Why is each nudge small?**

The same dials serve every sentence, so a big turn for one breaks many others.

**Who wrote the answer key in this stage of training?**

Nobody. The text did: the covered token is the answer.

**Words you now own**

- **Parameter (dial)**: One learned number saying how much one signal pushes on another.
- **Token**: A piece of text with a number. What a model reads and writes.
- **Byte pair encoding**: Building tokens by merging the most common neighbouring pair, again and again.
- **Model**: A wall of dials that turns tokens in into a chance for every next token.
- **Hallucination**: A fluent, confident, wrong guess, made because there is always a next token.
- **Loss**: The score for how far off a guess was. Lower is better.
- **Gradient**: The direction each dial should turn to lower the loss.
- **Training**: The loop: attempt, measure the mistake, feed it back.
- **Self-supervised learning**: Learning where the text supplies its own answers.

## In your build

- Your database is the record, the orange box. The model is the dials, the purple box. Every AI app uses both, side by side.
- The hallucinated track list in [Lecture 9](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/notes#s04) was a weak pattern with no "not found". In [Lecture 10](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s02) you pasted the real tracks into the prompt and the score went from 1 to 5 to 7. Function calling, drawn on the whiteboard that day, lets the model ask your server for the record instead of you pasting it.
- Tokens are what you are billed for, and what the context limit counts.
- The temperature setting in the Groq playground sets how often the dice pick a less likely token. In [Lecture 10](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s05), temperature 0 still gave a wrong answer, just the same one every time: turning off the dice does not add a missing fact.
- You cannot add a fact to the dials yourself. Put it in the prompt, as in [Lecture 10](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes).
