---
title: AI Delegation Framework
page: https://100x-curriculum.vercel.app/c8/delegation-framework/
file: c8/delegation-framework/index.html
taken: 2026-11-27
site_commit: 4fd0f0d
words: 1259
---

# AI Delegation Framework

AI can now do whole tasks step by step; this page helps you decide which of yours to hand over, which to keep, and how to check the work.

> Sketch: Your job, drawn as a bundle of tasks: weekly report, client calls, competitor scan, sign-offs. Each task goes through one question, can you check it? It comes out in one of three places. Automate, amber: a rule checks it, so AI does it alone. Augment, violet: criteria you wrote check it, so AI drafts and you approve. Stays human, green: nothing checks it reliably, so you keep it.

1. List your tasks
2. Can you check it?
3. Sort your tasks
4. Test, then learn from failures

## The idea

Every job is a bundle of tasks. Whether AI should take one comes down to a single question: **can you check that it was done well?** The answer puts each task in one of three places.

- **Automate.** A simple rule can check it, such as "the totals match the source sheet". Once AI proves itself, it does the task alone.
- **Augment.** No rule checks it, but you can write down what a good result looks like. AI drafts and you approve.
- **Stays human.** Nothing can check it reliably: a hard conversation, work done by hand, a decision you sign. You keep it.

The written check is called a **verifier**. The steps below walk you through writing one for each of your own tasks.

## Step 1: list your tasks

List tasks from your actual job. Each one should pass two tests. **It repeats**: you do it every day, or every other day. **It matters**: automating it would really pay off. Ordering groceries repeats, but it unlocks nothing. Daily competitor research, a weekly report, a queue of support tickets: those are worth a look.

What do you do?

Type your job title the way you would say it, and press Enter. It is only used to suggest tasks.

### Your tasks

One line per task, the way you would log it: "send the weekly sales summary to the regional head", not "reporting". Start with three, up to 12, with how often and how long each time.

## Step 2: can you check it?

This is the filter that decides everything. For each task, ask: how would I know it was done well? If you can't say, keep it for now: a coaching conversation is hard to score. If you can, write the **verifier**: the checklist a good result has to pass.

A verifier, for example: competitor research for a headphone brand

- Every rival covered
- Live sources cited
- What changed is flagged
- Ends with a plan for today

That checklist is what lets AI work without you watching. The rule: **if you can't check a task, don't automate it**. AI does best wherever its results can be checked.

### Write the verifier for each task

For an amber task, write the rule a program could run. For a violet one, write up to three criteria that two reviewers would apply the same way. Press Test and Jev checks that each verifier is specific enough to use. A violet task stays with you until its criteria pass.

## Step 3: sort your tasks

Each task lands where its check puts it. A rule checks it: **automate**. Criteria you wrote check it: **augment**. Nothing checks it reliably: it **stays human**. Whatever AI takes on adds a **new task** for you: checking its work.

Scroll through yours, then change any answer you disagree with.

Stays human Augment Automate New task

## Your tasks, one by one

Jev's sort is a starting point; you know your job better. Change any colour, and say whether a mistake would be cheap to undo. The map above updates.

## Step 4: test, then learn from failures

Give one task to an AI tool and run it ten times. Score every run against your verifier. If your data can't leave your machine, pick a tool that runs locally.

Task

Tap a run to score it: pass, fail, or not run yet.

Don't throw the failures away. Correct each one and you have an example of what good looks like: use it to sharpen your instructions and your verifier, then run again.

## The whole loop

Everything above, as a loop you repeat. Each move only matters once the one before it holds; the ticks show how far you got on this page.

Colours on this page. Amber: a rule checks it. Violet: criteria you wrote check it. Green: nothing reliable checks it, because it happens live, by hand, under your signature or only shows results much later. Coral: the new task of checking the AI's work.

## This week

**Pick one task**One that repeats and matters. **Write its verifier**The checklist a good result has to pass. **Hand it to AI**Ten test runs, scored against the verifier.

> Hand over what you can check. Keep what you can’t.

## Sources

***** Jev is an AI model from TypeSafe. It reads each task and asks whether it can be checked, and TypeSafe doesn't train on your tasks. Jev is paid, so checking needs a Google login, and each person gets 60 checks a day. Your email stays in your browser's sign-in cookie. We keep only a one-way code of your account, and Jev's answers for 30 days so the same task isn't paid for twice. [Privacy](https://100x-curriculum.vercel.app/privacy)

**How the sort works, and where the data comes from**

- **Sorting**: Each task goes to [TypeSafe's Jev 1.13](https://docs.typesafe.ai) (pinned to jev-1.13.0) with seven narrow questions: the three-bucket question asked twice with the options in opposite orders, then whether a fixed rule could check it, whether criteria could be written, whether it happens live, by hand or under a signature, whether AI could reach the inputs, and whether a mistake could be undone. The page's code combines the answers; when they disagree or sit near the middle, it asks you instead of guessing. Each verifier you write goes back to Jev to test whether it is a rule, clear criteria, and about the task. On 300 labelled tasks from software engineers, founders, management consultants and IT services staff, the sort matches the label 96% of the time (macro-F1 0.96), keeps 92% of the tasks that should stay with you, and asks you a question on 3%; verifiers you write are judged right 97% of the time (19 Oct 2026). Jev reads literally and can be wrong: override any colour when you know better.
- **Suggestions**: Task suggestions come from O*NET (below) and a bank of about 1,500 tasks written for this page for Indian and global roles.
- **O*NET**: Jobs, tasks, importance and frequency ratings from the [O*NET 31.0 Database](https://www.onetcenter.org/database.html) by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA), used under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. O*NET® is a trademark of USDOL/ETA. The suggested minutes, and the default answers used when Jev can't be reached, are this page's own estimates from those ratings and the task wording; USDOL/ETA has not approved or endorsed them.
- **Further reading**: Anthropic’s Economic Index, a running study of how people use AI at work, which also breaks jobs into tasks: [Economic primitives, Jan 2026](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report) · [Learning curves, Mar 2026](https://www.anthropic.com/research/economic-index-march-2026-report) · [Cadences, Jun 2026](https://www.anthropic.com/research/economic-index-june-2026-report) · [open dataset](https://huggingface.co/datasets/Anthropic/EconomicIndex)
- **Verifier's law**: [Jason Wei, Asymmetry of verification and verifier's law](https://www.jasonwei.net/blog/asymmetry-of-verification-and-verifiers-law). The idea behind step 2: tasks that are easy to check are the ones AI takes over first.
