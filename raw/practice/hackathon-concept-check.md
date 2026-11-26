---
title: Concept Check brief
page: https://100x-curriculum.vercel.app/c8/module-2/hackathon/concept-check
file: c8/module-2/hackathon/concept-check.html
taken: 2026-11-27
site_commit: 4fd0f0d
words: 1126
---

[Hackathon](https://100x-curriculum.vercel.app/c8/module-2/hackathon/#problems)/Problem 3 of 3

# Concept Check

Find where a learner stops understanding and starts reciting.

Ask a classmate why the API key can’t live in the browser. They start well. By the third sentence they’re saying “for security reasons”. **The words keep coming. The thinking has stopped.** Point at that sentence, ask one question about what breaks, and see if they can work it out.

**Teaches** How to judge a judgment about someone’s mind.

Input

A Module 2 idea, explained in their own words

Process

Find the recited sentence, ask one follow-up

Output

The sentence, the follow-up, and a new case to try

You win when**They work out a case they hadn’t seen.**Write your bar before you build, for example: failed a fresh case before the follow-up, passed a different one after.

Test with a classmate

A classmate who says they get it.

And a stranger

A cohort-mate you have never worked with, or anyone outside the cohort. They have never seen your app and get no help from you.

## Five moves, on this problem

Each one is a lecture from the last four weeks.

**DiscoveryDo it by handGreen by Sun 3 PM**

- Sit with two classmates who say they get one of the ideas below. You are Concept Check.
- Ask them to work it out, not define it. Push with why, and what breaks without it.
- Mark the sentence where it turned into a phrase. Ask one follow-up.
- Then give a new case they haven’t seen. Each case, with its known answer, is a golden pair. Write ten.

**Ideas to test.** Why does a backend exist at all? · What does one API call carry? · Why can’t the key live in the browser? · Why does the app forget without storage? · Why does the pointer sit on the many side? · Why is history a row, not a cell? · How do you decide where a piece lives?

**Sit with it.** Did both break at the same sentence? That is worth a lot.

Uses [Aarav's discovery](https://100x-curriculum.vercel.app/c8/module-2/what-to-build/aarav-example)[Golden pairs](https://100x-curriculum.vercel.app/c8/building-ui-notes#s05)[Verifier threshold](https://100x-curriculum.vercel.app/c8/building-ui-notes#s06)

**User interfaceNeeds firstGreen by Sun 9 PM**

- Write what it must do, with no tools named: take an idea, take an explanation, point at one sentence, ask one follow-up, take a second try, give a new case.
- Replay your by-hand session. When you pointed at the sentence, did they argue, go quiet or try again? Each needs a different screen.

**Sit with it.** Does a learner need a conversation here, or one question and one answer?

Uses [Search, form or chat](https://100x-curriculum.vercel.app/c8/building-ui-notes#s09)[Two systems, one interface](https://100x-curriculum.vercel.app/c8/building-ui-notes#s08)

**System designDraw the lineGreen by Sun 9 PM**

- Draw the boxes: UI, your server, the LLM, the database. Write whose machine each lives on.
- The explanation and your instructions go to the LLM as one package. The key stays on your server.
- Split what code decides from what AI decides. Circle the no-go. The line is drawn below.

**Sit with it.** Who decides they understand now? That is the whole project.

Uses [High-level design](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s07)[Prompt + input = package](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/notes#s11)[Strip it to the function](https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/notes#s06)

**DataLock the dataDrawn Sun 9 PM, locked Mon 9 PM**

- Write the questions your app must answer next week. Those decide what is worth storing.
- Every attempt is a row. The second try points at the gap it answers.
- Is the list of ideas a table, or a fixed list you ship? Decide, and say why.

**Sit with it.** Your best question crosses learners. Can your tables answer it without showing anyone’s name?

Uses [What is worth storing](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s08)[Things, facts, links](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s09)[Keys and pointers](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s10)[History is a row](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s11)

**User testingWatch them use itTue 9 AM, then Tue 9 PM**

- Your classmate tries an idea you haven’t tested them on.
- Your stranger uses it alone. You watch, you don’t help.
- Write down what they did: the fresh case before, and the different fresh case after.
- Write the one surprise: where real learners broke your plan.

**Sit with it.** Did they work it out, or recite a better phrase?

Uses [End-to-end MVP](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/)

## Draw the line

Draw yours on paper. This is where to start, not the answer.

### Code decides

Same input, same answer, every time.

- The list of ideas
- The new cases and their known answers
- Every attempt, with a time
- Passed or not, against the answer key

Your callWho judges the second try?

### AI decides

Judgment. Can differ run to run.

- Finding the recited sentence
- Writing the one follow-up
- **No-go**The model decides on its own that they understand now.

A model asked “do they understand now?” says yes, kindly, to everyone. **The new case has an answer you wrote before the session. That answer is the judge, not the model’s mood.**

## What is worth storing

The questions it must answer tomorrow. Draw the tables that answer them.

- Which idea does this learner keep reciting?
- Did the second try pass a new case?
- Which sentence do most learners recite?

The one link that is your proof`retry`→`gap`

The second try points at the gap it answers. Without it you can’t show a gap was named and then closed.

- **Consent first.** Recording a classmate thinking out loud needs a yes.
- **Store the least.** Their explanation, not their name in the shared view.

## Watch them use it

What they did, not what they said.

### Counts

- Failed a new case before, passed a different one after
- The recited sentence, quoted
- A follow-up that didn’t work, and what you tried next

### Doesn’t count

- “That was helpful”
- The same phrase, said faster
- A case they’d already seen

## Traps

- **A quiz.** Picking from four options tests recognition. You are testing the opposite.
- **A soft judge.** The model passes everyone.
- **Ideas they never met.** Stick to Module 2.
- **A follow-up that gives the answer.** Ask what breaks. Don’t tell them.

## Your filled template

Copy it into a doc. Fill it as you go. It is what you submit.

Concept Check template

```
CONCEPT CHECK SUBMISSIONName / track:Live link:Public repo:MOVE 1, BY HANDPerson 1 and 2, idea tested, raw record (with consent):The sentence where it became a phrase:Follow-up used / new case before and after:Golden pairs (new cases with answers, link):MOVE 2, NEEDS FIRSTNeed list:What they did when I pointed at the sentence, and the interface it picked:MOVE 3, THE LINE[photo of the drawing]Code decides:AI decides:Who judges the second try, and its failure mode:MOVE 4, THE DATA[photo of the tables, retry -> gap link marked]MOVE 5, WATCH THEMClassmate: case before / follow-up / case after:Stranger: case before / follow-up / case after:The surprise:
```
