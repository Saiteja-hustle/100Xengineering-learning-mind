---
title: Building UI: Design to Code
page: https://100x-curriculum.vercel.app/c8/building-ui-notes
file: c8/building-ui-notes.html
lecture: 4
about: Post-read notes · Live Lecture 04 · Code track
taken: 2026-11-27
site_commit: 4fd0f0d
words: 3306
---

# Building UI: Design to Code

From Aarav's Friday status report to four lines of Gradio, by way of a vote that lost.

Instructor: Siddhant GoswamiCohort 8 · Module 2Reading time ≈ 18 min

The one thing to keep

You do not choose an interface. You derive it from the output your user needs. Write the ideal input and ideal output first, replay what your user will do with that output, and the interface falls out of the replay. The room voted 17 to 13 for a search box, and one follow-up question about a single word in the plan overturned the vote. Code is the last step, and in Gradio it is four lines that restate the whiteboard.

## How to read these notes

This was a design session that ended in code. Most of the two hours went on the part beginners skip: input, output, golden pairs, a verifier, and the reasoning behind one interface choice. The Gradio part is short on purpose.

Read once, slowly

#### Sections 2 to 9

With your own observation open beside them.

Come back to

#### Sections 11 to 13

When you sit down to install and run.

Stands on

#### Assignment 1, the Lecture 1 verifier game, yesterday's interface lecture

Observation, hypothesis, one user. Two systems, a common language, a set of rules.

## 01 The Room Check: Who Had Done Week 0

We opened with a hand count. The prerequisite for this session was one observation, one hypothesis and a conversation with at least one real user. More than 10 people in the room had done it; a single interview counted.

Two framing points came before any design. First, you are not married to one observation. The Assignment 1 deadline is 9 October, and until then the more observations you try and the more people you speak to, the better you get at testing your assumptions against the world. Second, that is the skill that matters now. When building becomes a commodity, finding the right users and solving their problem is the part AI cannot yet do. That is why it is part one of the journey.

## 02 Start From One Person, Not a Persona

The worked example was Aarav, the business analyst at a mid-sized IT company in Pune, sitting at his desk with three tabs open, AI-aware and overwhelmed. The observation behind him: ambitious early career professionals in urban India arrive AI-aware and motivated, but fail at selection, scoping and first proof. They see AI at the category level (sales automation, HR tools, a productivity agent) and cannot turn it into one grounded workflow. Notice what the observation does not contain: a solution. An observation reports what you saw, from lived experience, and stops.

The hypothesis then states the assumption and how to test it: they are stuck because they lack a method to go from broad AI possibility to one scoped workflow. The test: provide a structured workflow diagnosis system followed by a guided build sprint, and 60% of active students will identify one real user, map one repeated workflow, build a working AI-assisted version and present a credible demo within 90 days. At 10 people, that is 6 of 10.

Then the move that shapes everything after it: do not solve for a category (marketers, cafe owners, doctors). Solve for one named person. Once it works for that one person, talk to more people like them. That is how the test base grows.

## 03 The Cheapest Test Is Three Boxes on a Whiteboard

The hypothesis names two solutions: the diagnosis system (part one) and the build sprint (part two). Siddhant took only part one and asked for the cheapest way to test it with Aarav. The answer on the whiteboard was three boxes.

Input

**A text field**Aarav describes a workflow he repeats, in 3 to 4 lines

→

Process

**A Done button**Whatever turns the description into a plan

→

Output

**A plan comes back**For automating part of the workflow

The input came from a message to Aarav: what is the one thing you repeat every day or every week, in 3 to 4 lines? Say he replies that he opens Jira, checks status, and emails his manager an update. That reply, compressed, is the input. The output is a plan for automating part of it. And the success test is not whether Aarav likes the plan. It is whether following it saves him time, say 1 hour a week. If it saves nothing, the impact is zero and the plan failed.

No code was written and no system was designed. **Designing** meant understanding what the user needs and the minimum solution that tests it. It does not mean opening Figma.

## 04 Prateek's Observation, and the Stranger Test

Prateek posted his in chat: organizational project knowledge exists, but access depends on personal memory and network, so under deadline pressure people reuse the precedent they remember rather than the best fit, and nobody sees what was not found.

Observation · too generic

Hand it to a stranger outside your industry: could they picture the problem? "Organization" does not say finance, healthcare or education, and an organization is not a person. Name the one person in the team who hits this most often, with their designation, and write the observation from their point of view.

Hypothesis · no number

"Noticeably faster" cannot be falsified. Add a measurement and a stop rule. Without one, you keep spending time with no signal for when to pivot.

Input and output · good

Senior experts with 10 years of experience retrieving a specific fact or project assumption, and getting back a concise, source-grounded answer they can check against the reference document. Specific and concise.

The format everyone was asked to post in the code track channel on Discord: **observation, North Star, hypothesis, user, input, output.**

## 05 Ten Golden Pairs Before One Line of Code

One input and one output is an example. It is not enough to build against. Write at least 10 to 20 pairs; for production it can be 100 to 200. Each pair is the exact text a real user would type and the output that would solve their problem, gathered by talking to real users. If you cannot talk to your users, do not move ahead. If you are the user, write them yourself and check them with people like you.

This is the **golden dataset**: ideal input and output pairs. The output you believe solves the user's problem, paired with its input, many times over. The same idea returns in the probabilistic module for evals and fine-tuning.

Siddhant called back the Lecture 1 game: how do you verify an app that adds two numbers? You write 1 + 2 = 3 and a few more, paste them in, and compare. Same output, it works. Different output, it does not. The golden dataset is what lets you decide whether your verifier will be deterministic, probabilistic or a human in the loop.

## 06 The Verifier Is a Threshold, Worked in Minutes

Say the email step is Aarav's biggest time sink: 15 minutes a day by hand. Drag the slider to see when the plan passes the 1 hour a week bar.

Minutes the email step takes with the plan (was 15)

Saved per day

#### 10 min

Saved per 5-day week

#### 50 min

With the plan it takes 5. That saves 10 minutes a day, and over a 5-day week, 50 minutes, close to the 1 hour threshold. The plan passes. Now say the plan cuts it only to 10 minutes. That saves 5 a day, 25 minutes a week, below the threshold. Same plan shape, same tool, and it fails.

The verifier rule

A good output is one that clears a number you wrote down before you built anything. The verifier is your codified definition of good, and it only exists if you know the user well enough to name the baseline and the threshold. Anyone can prompt a demo; without a threshold it is a demo, not impact.

The written verifier for Aarav's first golden pair asked for four things in the output: a metric with a baseline, the named bottleneck, a test on past input with known answers, and a list of what is out of scope.

## 07 Test-Driven Development, Written in English

This is an old idea. **Test-driven development (TDD)** says write the test before the software; once the software passes your codified tests, you know it works. Siddhant used it heavily before AI and admitted it is hard to keep up, which is why few people do. What changes now is only the language: most of the tests you write will be in English. The philosophy does not change.

He tied it back to day one: almost everyone uses AI, utilization sits under 20%, and the impact on real earnings is in single digits. Building without a verifier is how that gap stays wide.

The spec now reads: observation, North Star, hypothesis, user, golden dataset, verifiers. Mask anything proprietary (use percentages or X, Y, Z) but share it, because that is what makes feedback possible. The North Star sits slightly outside the spec and tells you if you are still pointed the right way.

## 08 Two Systems, One Interface

Back to yesterday's question. Two systems: Aarav, a human, and a workflow diagnosis plan generator that can run on a machine. What sits between them? Anupma answered it: a **user interface**. It needs a common language (English, text fields) and a set of rules (the web's HTTP). Aarav's prerequisites are a PC, a browser and an internet connection.

The golden pair Siddhant wrote live, pair 1, was concrete enough to design against:

Golden pair 1 · input

"I'm a business analyst at a mid-sized IT company in Pune. Every Friday, I make the weekly status report for our client. I open Jira, filter tickets closed this week, copy them into a Word template, then go through email and Slack to find blockers... Takes around 3 hours. My manager usually edits the risk section because I miss things."

From it: the input type is text and the output type is text. That has a useful side effect. If both ends are text, you can run a **manual MVP** before building anything: take Aarav's description on a call, write the plan yourself (with or without ChatGPT), send it as a document, and see if it saves him time.

## 09 The Vote That Lost

Three candidate interfaces went on screen: a Google-style search box, a Google Form, and a chat. The room voted.

Search box

17

Form

3

Chat

13

| Interface | What the replay showed |
| --- | --- |
| Search box text in, results out | No memory and no context. A follow-up means retyping the whole description, and an AI-generated plan may come back different each run. |
| Form many fields, uploads | Multiple fields Aarav does not need, and no way to ask about the plan once it arrives. |
| Chat winner | Holds context, supports follow-ups until Aarav is satisfied. |

Then Siddhant replayed the golden output: a day-by-day build plan with time saved as the metric. Aarav reads it and asks:

The follow-up

"What does backtesting mean?"

Exactly the kind of question Antriksh had just asked about golden datasets. How do you ask Google a follow-up? Swasti named the cost: Aarav would have to remember the plan, retype everything, and search again. Anupma named the missing property: no memory, no context. Bhavani added that it does not look like a conversation. The majority choice fell to one question, and the golden output is what surfaced it.

The interface does not come first

Pick the interface after you replay the user's conversation with your ideal output, never before. The winning vote was made on intuition; the correct answer came from a single realistic follow-up.

Rule of thumb for now: around 90% of first problems fit one of these three.

Search

#### One query, one answer back

Form

#### Many inputs

Chat

#### Follow-ups that need memory and context

Build the cheapest one first, and do not add anything until it is verified. That is the **V0**, or MVP.

## 10 Vibe Code or First Principles: The Difference Is Control

Two routes to the same chat UI. Vibe code it: one prompt to Claude Code, Lovable, OpenAI or Gemini. Or write it from first principles in Python, with AI allowed, but understanding what every line does and why it is there. Both produce a working chat. The difference is control. Siddhant did not say which is better. Tonight's task is to do both and write a three-line review of what each gave you.

## 11 Why Python, and Why Gradio

The web is HTML. Styling and scripting languages grew around it, and JavaScript came from that; Python was never part of web development. Until about 2021, Siddhant taught UI in JavaScript, HTML and CSS, and the repeated feedback was that beginners had to learn three languages to ship one thing. In 2026, Python libraries bridge that gap, so one language covers the next 16 weeks.

| Library | Use it for |
| --- | --- |
| Gradio | Chat, forms, search-style inputs: any interface without heavy charts. Siddhant's default. Part of Hugging Face and the open-source AI ecosystem; AUTOMATIC1111, the Stable Diffusion UI with about 165,000 stars, runs on it. |
| Streamlit | Data-heavy front ends: dashboards and charts that update. Comes next week. |

Today's job is a chat that takes input and returns output, so Gradio.

## 12 Four Lines That Are the Whiteboard

The Gradio Hello World takes a name and returns a greeting. Hover a line to see which box of the whiteboard it is.

Input · the thing in the bracketsProcess · the bodyOutput · what follows returnInterface · gr.Interface

Read it as the whiteboard. The function argument is the input. What follows return is the output. The function body is the **process** that turns one into the other, which here is almost nothing. `gr.Interface` is the interface from section 8: it declares the input type and the output type, the common language and the rules. `fn` just means function. This is the smiley exercise from yesterday, solved: you could not make Siddhant draw a smiley without a shared language and rules; Gradio gives you both for machines.

For chat, swap the interface. Gradio's own chat example just echoes you:

Same template: define the input, the output and the process, then hand the function to the interface. Later the process becomes a call to a model. For now, echo is enough.

One instruction repeated: learn Gradio from [its documentation](https://gradio.app/docs), not from an LLM. Asking Claude gets you an answer; reading the docs gets you the rabbit holes in the left rail (website widgets, Slack bots, Discord bots). Siddhant's first app for the cohort was a Discord bot running on Gradio.

## 13 Setting Up, and the Errors You Should Want Tonight

1. **Install Python** from the official site. Two or three steps for your operating system. More than 16 people in the room already had it.
2. **Install one IDE.** Google Antigravity, Cursor or VS Code. An IDE is a notepad for code where you read and review before you push anything anywhere. VS Code is fully free; Antigravity is free with generous limits; Cursor has a paid plan for its models.
3. **Make a folder** (Siddhant used `100x test` on the desktop), open it in the IDE, create `app.py` and paste the Hello World.
4. **Run** `pip install gradio`, then `python app.py`, and open the local link it prints.

You will hit errors: Python not found, Gradio not installed. That is the point. Solving them yourself is the start of the debugging muscle. If def, return and functions are unfamiliar, finish the [Python bigbinary prerequisite](https://courses.bigbinaryacademy.com/learn-python/) first; lectures will not teach Python syntax. The next office hour reviews your work and your errors, then deploys it to a shareable link.

Step-by-step setup with tests for each tick: [the office hour guide](https://100x-curriculum.vercel.app/c8/office-hour-guide#s07) and [the checklist](https://100x-curriculum.vercel.app/c8/tick-list).

## 14 From the Q&A

**Charu: trackers in, exception table out, form or chat?**

Siddhant declined to answer without the spec. Interface design is contextual: who is the user, what is their goal, what do the ideal input and output look like. Walk your user's journey the way we walked Aarav's, then ask.

**Kandarp: my project is building WhatsApp agents.**

That is solution-first. Naming the solution in the first line leaves you choosing between options with nothing to decide by. Start from observation, input, output and process.

**My hypothesis changes after every interview.**

Then do not build yet. To learn the process, use Aarav's documents. Spend real build hours only on a problem you can test with real people.

**Saiteja: first time coding, from marketing.**

You have company: across cohorts the split moved from 50-50 to about 60-40 first-time coders. Confidence takes time and comes from projects. Siddhant's own start: in a first-year break he built one app a day, end to end, deployed to a link, for 30 days. Try one app a day with other first-timers; today's is Hello World.

**Neha: a WhatsApp study group?**

Not officially, since the cohort cannot moderate or take responsibility for it. Discord and email are where 100x does. On a complex North Star: DM it on Discord; the goal is only the next 6 months.

**Mayuresh: not sure my problem is big or monetizable.**

It does not have to be. The process matters more than this outcome. A Cohort 6 student, a non-coder from the no-code track, built 100+ apps in 3 months; he has since raised funding. Volume compounds only if the projects point the same way.

**Should the North Star be a product?**

No. It is a direction, not a product. Most reduce to a better job or upskilling (define the role) or building something of your own (define what and for whom).

## 15 Vocabulary Installed Tonight

**Observation**What you saw a real person struggle with, from lived experience, with no solution in it.

**Hypothesis**Your assumed cause plus a test with a number, a deadline and a stop rule.

**Designing**Working out what the user needs and the minimum solution that tests it.

**Golden dataset**Ideal input and output pairs, from real users: 10 to 20 to start, 100 to 200 for production.

**Verifier**The check that decides if an output is good, usually a threshold against a baseline.

**TDD**Write the test before the software; now the test is often in English.

**Spec**Observation, North Star, hypothesis, user, golden dataset, verifiers.

**User interface**The interface between a human and a machine: a common language plus rules.

**Manual MVP**Running the input to output loop by hand before building any technology.

**V0 / MVP**The cheapest build that can test the hypothesis, and nothing more.

**Process**The function that turns input into output.

**IDE**An editor for reading, writing and reviewing code on your machine.

## 16 Action Block

- Post your spec in the code track channelObservation, North Star, hypothesis with a number, one named user, input, output.
- Write 10 golden pairs with a real userPlus one verifier with a baseline and a threshold.
- Replay one pair and write the follow-up your user will askPick search, form or chat from it.
- Get Hello World running locally in Gradio, then the chat echoKeep a list of every error you hit and how you fixed it.
- Build the chat twice and write the three-line reviewVibe coded and first principles.

Ticks save on this device

0 / 5

Start from the output. The interface follows.Next: [the practice set](https://100x-curriculum.vercel.app/c8/practice-set) turns this into one real user, ten golden pairs and a chat on your machine.
