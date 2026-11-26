---
title: API as the Second Interface
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/
file: c8/module-2/lecture-04-the-second-interface/index.html
lecture: 4
about: Cohort 8 · Module 2 · Lecture 4 · Sat 3 Oct 2026 · Both tracks · After the lecture
taken: 2026-11-27
site_commit: 4fd0f0d
words: 547
---

# API as the second interface

Your UI has a face and no brain. The brain lives on another machine. This week you make the two talk, one request at a time.

Start todayAll in the browserDue before the Lecture 5 practical, Fri 9 Oct

The lecture in one line

Every request between two machines carries four things: an address, an action, a key, and a package in a format both sides agree on. Every reply carries two: a code and a package.

01

## What we did in the lecture

| Round Three | The machine answered every message with a code. Each code forced one part: one sender, then the address, the action, the key, the package. |
| --- | --- |
| The six parts | Request: address, action, key, package. Reply: code, package. |
| The CRUD quiz | Create, Read, Update, Delete, spelled POST, GET, PUT or PATCH, DELETE. A Google search is a GET; asking an LLM is a POST, because it creates a new reply. |

[Read the lecture notes](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/notes) if you missed it or want the recap.

02

## Your path this week

1. **[Request Builder](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/request-builder): ten steps, about 90 minutes.** Real requests to real machines from this site: Read, Create, the real Round Three machine, breaking it on purpose, reading traffic in DevTools, a model on Groq, and where your key should live. Pick your track at the top; each step has the Python version for code and the box-by-box version for no-code.
2. **[Practice set](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/practice-set): submit five things.** A 201 from Aarav's service, your break-it table, a Groq 200 with two answers, where your key belongs, and your own API design. Post in the Discord channel before Fri 9 Oct.
3. **[Office hour](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/troubleshooting#s04): Thu 8 Oct, 8:30 pm IST.** Milestone: steps 1 to 8 done and a draft of your API table. Bring one question in the template, and any request that would not work.

03

## When you need it

[StuckTroubleshootingSearch an error, see which part it points to and how to fix it, and how to ask for help.](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/troubleshooting) [GuideReading the Network tabFind the six parts in your own requests, then in ChatGPT's.](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/network-tab) [GuideKeysWhat Bearer means, where a key lives, and what to do the minute one leaks.](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/key-safety) [Keep openKitEvery link and command, the Python bridge, the no-code mapping, and the words.](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/kit) [Optional deep diveThe WireWhy a request has exactly these parts: six problems from Morse code to JSON.](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/the-wire)

04

## Dates

| Office hour | Thu 8 Oct, 8:30 pm IST · Milestone: steps 1 to 8 and a draft API table |
| --- | --- |
| Practice set | Post in the Discord channel before the Lecture 5 practical |
| Assignment 1 | Due Fri 9 Oct |
| Lecture 5 · Building APIs and backend | Fri 9 Oct · Code track: Python, requests, Gradio · No-code track: Antigravity |
| Lecture 6 · Databases and domain modelling | Sat 10 Oct · Where should the diagnoses live? |
| Lecture 8 · End to end MVP | Sat 17 Oct · A live URL in a real user's hands, then the hackathon |

The door is deterministic. What comes through it is probabilistic.Back to the curriculum map
