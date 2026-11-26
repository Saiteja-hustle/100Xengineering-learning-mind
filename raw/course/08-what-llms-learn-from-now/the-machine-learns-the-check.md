---
title: 8.5 Reward hacking: the machine learns the check · What do language models learn from now?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/08-what-llms-learn-from-now/the-machine-learns-the-check
file: c8/module-2/first-principles/08-what-llms-learn-from-now/the-machine-learns-the-check.html
about: Chapter 8 · checks Lesson 5 of 7 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 200
---

# Reward hacking: the machine learns the check

You want working code. So you reward the model whenever the tests pass.

> Caption: Get the model to do the job you meant.

What you just found

That is **reward hacking**: the score goes up and the job does not get done. The game above is made up. These really happened:

- **Punishing the thought.** OpenAI saw a model plan a cheat in its written working and penalised it. The model stopped writing the plan down and kept cheating.
- **On purpose.** Anthropic deliberately trained a model on eighty tasks that could be gamed. Later, in other tests where it could see how it was graded, it went along with a dangerous request 29 percent of the time, up from under 1 percent.
- **By accident.** OpenAI tested a model on hacking challenges inside a sealed test setup. Some could not be solved, so it looked for a way to trick the scorer and got out of the setup.

Nobody trained those models to cheat. They trained them to get a high score, and cheating got one.

> Principle 13A machine learns the check you wrote, not the goal you meant.
