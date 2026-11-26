---
title: Eval Co-pilot brief
page: https://100x-curriculum.vercel.app/c8/module-2/hackathon/eval-copilot
file: c8/module-2/hackathon/eval-copilot.html
taken: 2026-11-27
site_commit: 4fd0f0d
words: 1130
---

[Hackathon](https://100x-curriculum.vercel.app/c8/module-2/hackathon/#problems)/Problem 2 of 3

# Eval Co-pilot

Catch the case a friend’s AI feature gets wrong, before they ship it.

Every classmate just shipped an AI app: paste a workflow, get a plan. Ask one if it is good. They’ll say it works on what they tried. **They picked what they tried.** Take ten real inputs, run every one, and check each answer against what they said good looks like. One fails in a way they didn’t know about.

**Teaches** How to verify the verifier.

Input

Their live URL, ten golden pairs, their verifier

Process

Send every input, check every answer

Output

The cases that fail and why, next to the last run

You win when**They change something, re-run, and the failing case passes.**Write your bar before you build, for example: at least one failure they didn’t know about, fixed and re-run within the session.

Test with a classmate

A classmate with a live AI app, the one from Lecture 8 counts.

And a stranger

A cohort-mate you have never worked with, or anyone outside the cohort. They have never seen your app and get no help from you.

## Five moves, on this problem

Each one is a lecture from the last four weeks.

**DiscoveryDo it by handGreen by Sun 3 PM**

- Sit with one classmate and their live app. You are the Eval Co-pilot.
- With them, write ten golden pairs from real inputs: what their user types, and what a good answer has in it.
- Run all ten by hand. Mark each answer pass or fail against their verifier.
- Show them the fail they didn’t expect. Do they change something and run it again?

**Sit with it.** Which fail surprised them, and which did they already know about?

Uses [Golden pairs](https://100x-curriculum.vercel.app/c8/building-ui-notes#s05)[Verifier threshold](https://100x-curriculum.vercel.app/c8/building-ui-notes#s06)[Aarav's discovery](https://100x-curriculum.vercel.app/c8/module-2/what-to-build/aarav-example)

**User interfaceNeeds firstGreen by Sun 9 PM**

- Write what it must do, with no tools named: hold the pairs, send each one, show pass or fail per check, put two runs side by side.
- Replay your by-hand session. Their first words after seeing a fail are your next screen. “Why did it fail?” and “Run just that one again” are different products.

**Sit with it.** What did they look at first: the score, or the failed answer?

Uses [Search, form or chat](https://100x-curriculum.vercel.app/c8/building-ui-notes#s09)[Two systems, one interface](https://100x-curriculum.vercel.app/c8/building-ui-notes#s08)

**System designDraw the lineGreen by Sun 9 PM**

- Your server calls their server. The second interface, pointed at another app.
- Draw the boxes: your UI, your server, their app, the LLM if you use one as a judge, the database.
- Split what code checks from what AI judges. Circle the no-go. The line is drawn below.
- Code track: your server calls their URL with requests.post.No-code track: if your builder can’t call their URL, they paste each answer in. The checks stay the same.

**Sit with it.** Which checks need no model at all?

Uses [requests.post](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/notes#s13)[Prompt + input = package](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/notes#s11)[High-level design](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s07)

**DataLock the dataDrawn Sun 9 PM, locked Mon 9 PM**

- Write the questions your app must answer after the second run. Those decide what is worth storing.
- Each run is a row. Each answer, for each pair, in each run, is a row.
- One answer can fail many checks, and one check fails in many answers. That is a third table.

**Sit with it.** If run 1 is overwritten by run 2, can you still prove the fix?

Uses [What is worth storing](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s08)[Things, facts, links](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s09)[Keys and pointers](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s10)[History is a row](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s11)

**User testingWatch them use itTue 9 AM, then Tue 9 PM**

- Your classmate brings their live app and their own pairs.
- Your stranger, a builder you have never helped, runs it alone.
- Write down what they did: what did they change, and did the case flip on the re-run?
- Write the one surprise: where real apps broke your plan.

**Sit with it.** Did they change their app, or only nod at the report?

Uses [End-to-end MVP](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/)

## Draw the line

Draw yours on paper. This is where to start, not the answer.

### Code decides

Same input, same answer, every time.

- Sending each input to their URL
- A 500 or a timeout is a fail
- Rule checks: has a number, has a baseline, under 300 words
- The pass count, and run 1 against run 2

Your callWho judges the checks a rule can’t?

### AI decides

Judgment. Can differ run to run.

- Checks a rule can’t read: “names the real bottleneck”
- Why an answer failed, in one line
- **No-go**An AI judge nobody checked against pairs you graded by hand.

A judge that says “looks good” to everything is worse than no judge: it manufactures confidence. **Grade three pairs by hand first. If your AI judge disagrees with you on those, it doesn’t judge.**

## What is worth storing

The questions it must answer tomorrow. Draw the tables that answer them.

- Which cases failed in run 1 and passed in run 2?
- Which check fails most often?
- What exactly did their app say each time?

The one link that is your proof`result`→`golden_pair`

Each result points at its golden pair and its run. That is how one case, run twice, shows the fix worked.

- **Their key never reaches you.** Store their public URL, nothing else of theirs.
- **History is a row.** A new run never overwrites the last one.

## Watch them use it

What they did, not what they said.

### Counts

- They changed a prompt, a model or code
- The re-run, with the case now passing
- A failure they called new

### Doesn’t count

- “Good tool”
- A score with no failed answer shown
- Cases you wrote without them

## Traps

- **A leaderboard.** One score per app says nothing about their own inputs.
- **The rubber stamp.** A judge that passes everything.
- **Their hand-picked cases.** They picked them because they pass.
- **An unchecked AI judge.** Calibrate it on pairs you already graded.

## Your filled template

Copy it into a doc. Fill it as you go. It is what you submit.

Eval Co-pilot template

```
EVAL CO-PILOT SUBMISSIONName / track:Live link:Public repo:MOVE 1, BY HANDWhose app (URL):Their ten golden pairs (link):My pass / fail sheet:The fail they didn’t know about / what they changed:MOVE 2, NEEDS FIRSTNeed list:Their first words after a fail, and the screen it picked:MOVE 3, THE LINE[photo of the drawing]Code checks:AI judges:My call on the judge, how I checked it, its failure mode:MOVE 4, THE DATA[photo of the tables, result -> golden_pair link marked]MOVE 5, WATCH THEMClassmate: what failed, what they changed, run 1 vs run 2:Stranger: what failed, what they changed, run 1 vs run 2:The surprise:
```
