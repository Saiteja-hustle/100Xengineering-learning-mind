---
title: Code track: Building UI pages
summary: The first code-track pages: Building UI notes, the 17 to 13 vote, golden pairs, verifier, Gradio setup, practice set, office hour of 1 October.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Code track: Building UI pages

Six code-track pages that go together, from lecture notes to a troubleshooting page. [Code track pages](../../raw/lectures/code-track-pages.md#building-ui-start-to-link)

- The sheet lists this as Lecture 3, "Building UI: Design to Deploy", on Sat 26 Sep 2026, a separate practical. [Sheet](../../raw/sheet/code-track.md#sat-26-sep-2026--3-building-ui-design-to-deploy)
- The notes page itself says "Live Lecture 04 · Code track". [Building UI notes](../../raw/lectures/code-track-building-ui-notes.md)
- The question: how do you pick an interface? The answer: derive it from the output your user needs, by replaying it. [Building UI notes](../../raw/lectures/code-track-building-ui-notes.md#building-ui-design-to-code)

## What happened, in order

- 01: More than 10 people had done the Week 0 prerequisite. [Notes, 01](../../raw/lectures/code-track-building-ui-notes.md#01-the-room-check-who-had-done-week-0)
- 02: Solve for one named person, Aarav, not a category. [Notes, 02](../../raw/lectures/code-track-building-ui-notes.md#02-start-from-one-person-not-a-persona)
- 03: The cheapest test is three boxes: a text field, a Done button, a plan back; success means saving 1 hour a week. [Notes, 03](../../raw/lectures/code-track-building-ui-notes.md#03-the-cheapest-test-is-three-boxes-on-a-whiteboard)
- 04: A learner's observation failed the stranger test. [Notes, 04](../../raw/lectures/code-track-building-ui-notes.md#04-prateeks-observation-and-the-stranger-test)
- 05: Write at least 10 to 20 golden pairs before code. [Notes, 05](../../raw/lectures/code-track-building-ui-notes.md#05-ten-golden-pairs-before-one-line-of-code)
- 06: The verifier: email step from 15 minutes to 5 saves 50 minutes a week and passes; to 10 saves 25 and fails. [Notes, 06](../../raw/lectures/code-track-building-ui-notes.md#06-the-verifier-is-a-threshold-worked-in-minutes)
- 07: Test-driven development, tests now mostly in English. [Notes, 07](../../raw/lectures/code-track-building-ui-notes.md#07-test-driven-development-written-in-english)
- 08: Golden pair 1 is the Friday status report, around 3 hours; text in, text out, so a manual MVP is possible. [Notes, 08](../../raw/lectures/code-track-building-ui-notes.md#08-two-systems-one-interface)
- 09: The room voted search 17, form 3, chat 13; the follow-up "What does backtesting mean?" made chat the winner. [Notes, 09](../../raw/lectures/code-track-building-ui-notes.md#09-the-vote-that-lost)
- 10: Vibe code or first principles: the difference is control. [Notes, 10](../../raw/lectures/code-track-building-ui-notes.md#10-vibe-code-or-first-principles-the-difference-is-control)
- 11 to 13: Why Gradio, the four-line Hello World, setup. [Notes, 11](../../raw/lectures/code-track-building-ui-notes.md#11-why-python-and-why-gradio)
- Office hour, 1 October 2026: specs reviewed, a forty-line template run live. [Office hour guide](../../raw/lectures/code-track-office-hour-guide.md#spec-first-then-forty-lines)

## Numbers to remember

- Golden pairs: 10 to 20 to start, 100 to 200 for production. [Notes, 15](../../raw/lectures/code-track-building-ui-notes.md#15-vocabulary-installed-tonight)
- Around 90% of first problems fit search, form or chat. [Notes, 09](../../raw/lectures/code-track-building-ui-notes.md#09-the-vote-that-lost)
- Gradio runs on port 7860, at http://127.0.0.1:7860. [Beginner kit, 4](../../raw/lectures/code-track-beginner-kit.md#4-words-you-will-meet)
- Hugging Face: two free Spaces, ZeroGPU, account must be 30 days old. [Beginner kit, 5](../../raw/lectures/code-track-beginner-kit.md#5-deploy-links-when-you-are-ready-not-before)

## Words it introduced

- Golden dataset: ideal input and output pairs, from real users. [Notes, 15](../../raw/lectures/code-track-building-ui-notes.md#15-vocabulary-installed-tonight)
- Verifier: the check that decides if an output is good, usually a threshold against a baseline. [Notes, 15](../../raw/lectures/code-track-building-ui-notes.md#15-vocabulary-installed-tonight)
- Spec: observation, North Star, hypothesis, user, golden dataset, verifiers. [Notes, 15](../../raw/lectures/code-track-building-ui-notes.md#15-vocabulary-installed-tonight)
- Manual MVP: running the input to output loop by hand before building any technology. [Notes, 15](../../raw/lectures/code-track-building-ui-notes.md#15-vocabulary-installed-tonight)
- V0 / MVP: the cheapest build that can test the hypothesis, and nothing more. [Notes, 15](../../raw/lectures/code-track-building-ui-notes.md#15-vocabulary-installed-tonight)
- Mocked intelligence: returning the golden output from a stored string. [Office hour guide](../../raw/lectures/code-track-office-hour-guide.md#vocabulary-installed-tonight)
- Follow-up cost: how cheap it is for the user to revise a request. [Office hour guide](../../raw/lectures/code-track-office-hour-guide.md#vocabulary-installed-tonight)

## After the lecture

- Practice set "Replay Before You Render": Track A is your own problem (preferred), Track B uses Aarav's documents plus 3 new pairs. [Practice set](../../raw/lectures/code-track-practice-set.md#02-track-a-your-own-problem-preferred)
- Submit 8 deliverables, from the spec to a three-line review. [Practice set, 05](../../raw/lectures/code-track-practice-set.md#05-what-to-submit)
- Post the spec in the code track channel before the next code lecture. [Checklist, 5](../../raw/lectures/code-track-tick-list.md#5-actions-this-week)
- Assignment 1 (First Proof) due Friday 9 October. [Checklist, 5](../../raw/lectures/code-track-tick-list.md#5-actions-this-week)

## Pages

- Lecture notes: [page](https://100x-curriculum.vercel.app/c8/building-ui-notes), [raw](../../raw/lectures/code-track-building-ui-notes.md)
- Practice set: [page](https://100x-curriculum.vercel.app/c8/practice-set), [raw](../../raw/lectures/code-track-practice-set.md)
- Office hour guide, setup and deploy: [page](https://100x-curriculum.vercel.app/c8/office-hour-guide), [raw](../../raw/lectures/code-track-office-hour-guide.md)
- Checklist of ticks and deliverables: [page](https://100x-curriculum.vercel.app/c8/tick-list), [raw](../../raw/lectures/code-track-tick-list.md)
- Beginner kit of links and commands: [page](https://100x-curriculum.vercel.app/c8/beginner-kit), [raw](../../raw/lectures/code-track-beginner-kit.md)
- Troubleshooting errors: [page](https://100x-curriculum.vercel.app/c8/troubleshooting), [raw](../../raw/lectures/code-track-troubleshooting.md)

See also: [Lecture 3](lecture-03.md), [Set up Python and Gradio](../how-to/set-up-python-and-gradio-first-time.md), [Deploy to Hugging Face Spaces](../how-to/deploy-a-gradio-app-to-hugging-face-spaces.md), [Fix common errors](../how-to/fix-common-python-and-gradio-errors.md)
