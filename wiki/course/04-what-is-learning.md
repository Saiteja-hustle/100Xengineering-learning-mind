---
title: Chapter 4: What is learning?
summary: Course chapter 4 (learning, 11 lessons, about 30 min): parameters, tokens, byte pair encoding, hallucination, loss, gradient, training, the recipe, Principles 7 to 9.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Chapter 4: What is learning?

Chapter 4 of From Sand to Language Models, "learning": 11 lessons, about 30 min. [Course page, The course](../../raw/course/index.md#the-course)

It answers: give a model "France" and out comes "Paris"; inside are billions of dials, nobody set one by hand, so who did? [Course page, The course](../../raw/course/index.md#the-course)

## The lessons, in order

- [4.1 Parameters: a memory that guesses](../../raw/course/04-what-is-learning/index.md): a line's two numbers are parameters, dials. Throw the sales away and the line still prices a house nobody sold.
- [4.2 The next-letter game](../../raw/course/04-what-is-learning/a-guessing-game.md): in 1951 Claude Shannon asked people for the next letter. A language model plays that game with tokens: pieces of text, often part of a word.
- [4.3 Tokens: who decided them?](../../raw/course/04-what-is-learning/who-decided-what-the-tokens-are.md): nobody picks them by hand; the machine counts and merges common pairs (byte pair encoding). About fifty thousand merges later, 25 bytes are 5 tokens. No text is ever unknown.
- [4.4 The first language model was a count](../../raw/course/04-what-is-learning/the-first-language-model-was-a-count.md): count what came after each token. Ask about a run of words it never saw and it has nothing: not found.
- [4.4, Principle 7](../../raw/course/04-what-is-learning/the-first-language-model-was-a-count.md): A count only knows what it saw. A pattern can guess what it didn't.
- [4.5 From a table to dials](../../raw/course/04-what-is-learning/from-a-table-to-dials.md): a wall of dials gives a chance for every next token. Cut-offs let it bend. It usually picks the likeliest, sometimes a roll of the dice.
- [4.6 Next token, again and again](../../raw/course/04-what-is-learning/one-job-repeated.md): one job, again and again. A model cannot say "not found"; where the pattern is weak it writes fluent, confident, wrong text: hallucination.
- [4.6, Principle 8](../../raw/course/04-what-is-learning/one-job-repeated.md): Everything a model writes is the next token, guessed from patterns.
- [4.7 Records and dials](../../raw/course/04-what-is-learning/records-and-dials.md): records (orange) for what must be exact, dials (purple) for what must be figured out. When the answer must be right, give the model the record and have it read before it writes.
- [4.8 Loss and gradient: which way to turn each dial](../../raw/course/04-what-is-learning/which-way-to-turn-each-dial.md): the loss scores how far off a guess was; the gradient is the slope; walking downhill is gradient descent. Every step is small, because the same dials serve every sentence.
- [4.9 Training, a trillion times](../../raw/course/04-what-is-learning/training.md): guess, measure the mistake, feed it back, a trillion times. Recent models read more than 15 trillion tokens.
- [4.10 What learning needs](../../raw/course/04-what-is-learning/what-learning-needs.md): the recipe: a goal, a way to measure the mistake, attempts, feedback. The text sets the answers: self-supervised learning. The only time to choose what goes in is before training.
- [4.10, Principle 9](../../raw/course/04-what-is-learning/what-learning-needs.md): Learning is reducing mistakes toward a goal, with feedback from every attempt.
- [4.11 Check yourself](../../raw/course/04-what-is-learning/check-yourself.md): questions on the chapter and where it shows up in your build.

## Words it names

- Parameter (dial): one learned number saying how much one signal pushes on another. [4.11](../../raw/course/04-what-is-learning/check-yourself.md)
- Token: a piece of text with a number. What a model reads and writes. [4.11](../../raw/course/04-what-is-learning/check-yourself.md)
- Byte pair encoding: building tokens by merging the most common neighbouring pair, again and again. [4.11](../../raw/course/04-what-is-learning/check-yourself.md)
- Model: a wall of dials that turns tokens in into a chance for every next token. [4.11](../../raw/course/04-what-is-learning/check-yourself.md)
- Hallucination: a fluent, confident, wrong guess, made because there is always a next token. [4.11](../../raw/course/04-what-is-learning/check-yourself.md)
- Loss: the score for how far off a guess was. Lower is better. [4.11](../../raw/course/04-what-is-learning/check-yourself.md)
- Gradient: the direction each dial should turn to lower the loss. [4.11](../../raw/course/04-what-is-learning/check-yourself.md)
- Training: the loop: attempt, measure the mistake, feed it back. [4.11](../../raw/course/04-what-is-learning/check-yourself.md)
- Self-supervised learning: learning where the text supplies its own answers. [4.11](../../raw/course/04-what-is-learning/check-yourself.md)

See also: [About the course](about-the-course.md), [Chapter 3](03-can-you-trust-a-machine.md), [Chapter 5](05-attention-and-transformers.md)
