---
title: Practice Set: Verify Your Own Job
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/practice-set
file: c8/module-2/lecture-09-llms-from-first-principles/practice-set.html
lecture: 9
about: Practice set 1 · Lectures 9 and 10 · Both tracks
taken: 2026-11-27
site_commit: 4fd0f0d
words: 815
---

# Verify your own job

One real working week. Every atomic task. A verifier, or the reason there isn't one.

Lecture 9, Fri 30 Oct, starts it. Lecture 10, Sat 31 Oct, adds one step. Practice set 2 follows.

The brief

Write your North Star. List every atomic task from last week. For each, write its success criteria, whether it moves your North Star, its verifier and verification type, and whether the data exists. [Copy the template](https://docs.google.com/spreadsheets/d/1QbuRsvhH9LpZIRgYKoDd83rMmXqLPTooGeY_55FzwNY/copy): Aarav's week is the first tab, yours is the second. After Lecture 10, test one task from it on the model. [Practice set 2](https://100x-curriculum.vercel.app/c8/module-2/practice-set-2-write-the-eval/) then turns that test into an eval.

## 01 Start with your North Star

One sentence, six months out: **By [month + year], I am [role or identity] doing [specific thing] at [level, income or scale].** Someone outside the cohort should be able to check it on the date. [Week 0 notes, sections 02 and 03.](https://100x-curriculum.vercel.app/c8/module-2/what-to-build/idea-to-app-notes#s02)

It decides what is worth verifying. An atomic task that does not move your North Star gets one line and nothing more.

## 02 Fill the sheet 0 of 5 ready

- Guess firstThe share of your tasks that are verifiable. Don't change it later.
- List last weekFrom your calendar, sent mail and Slack, not memory. One row per atomic task, with the time spent. Expect 25 to 60 rows.
- Success criteria, and does it move your North Star?What must be true for it to count as done. If it moves your North Star not at all, stop there.
- Verifier, verification type, dataThe verifier is a rule ("totals match finance's export") or a judge, a signal and a time ("manager · approves with no rework · same day"). Verification type: Rule, Judgment or Unverifiable. "It's subjective", or an answer that only comes months later, is Unverifiable. Data: how many past input and output pairs exist. Then the bucket: see Rules.
- Show it to your judgeAsk your manager or client: "Is this how you check my work?" Fix what they correct.

The three shares at the top of the sheet fill themselves.

**Not working right now?** Interview one person in the role you want about one specific day ("Open your calendar for last Tuesday: what did you produce, and who checked it?") and fill the sheet for their week.

## 03 Rules

- **Your week, from your records.** An LLM listing your role's tasks gives you the average job, not yours.
- **Bucket on the verifier and the data, not the verification type alone.** Automate when a rule catches mistakes and the data exists. Augment when a judge has to sign off. Human when it is unverifiable.
- **If a script or formula can produce it, no LLM.**
- **Company data stays on your machine.** In section 04, paste only what you are allowed to share, or a stand-in with the same shape.

## 04 After Lecture 10: test one task 0 of 2 ready

Pick one row you bucketed Automate or Augment. Find out what the model gets wrong, and what context it was missing.

- Write its golden pair firstOne real input from that task and the output you would accept, before you run anything. [Lecture 10 notes, section 06](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s06).
- Run it bare, then with context, and score bothGPT-OSS 120B in the [GroqCloud playground](https://console.groq.com/playground): the input alone, then with the data the answer needs pasted above it. Score each out of 10 against your ideal output. Beside the row, write both scores and what was missing. [Missing context, or the habit of never saying no?](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s04)

The lecture's run: 1 out of 10 bare, 5 with the real tracks pasted in. Still missing: the tools.

## 05 Share it 0 of 3 ready

- Your copy of the sheetEvery atomic task from last week, your North Star and your guess. Share it so anyone with the link can view.
- The tested rowFrom section 04: two scores and what was missing, in the same sheet.
- One line: what surprised youWhich task, and why.

Once you're done, share it on the Discord. We go through them in the office hour.

Stuck on a row? Write your best guess and move on; bring it to the office hour. For a second opinion on a bucket, paste your tasks into [the delegation framework](https://100x-curriculum.vercel.app/c8/delegation-framework/).

## 06 What happens next

**[Practice set 2: Write the eval](https://100x-curriculum.vercel.app/c8/module-2/practice-set-2-write-the-eval/).** Your score out of 10 in section 04 was by feel. Practice set 2 turns it into a check anyone could run the same way. Finish it before Lecture 11, Thu 12 Nov.

Then we build the bridge that gets the missing context to the model with no pasting. That build starts from this sheet, so a sharp verifier and real data matter. "Help the team" gets you four weeks of rewriting this sheet. [Verifier first, data second: notes, section 10.](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/notes#s10)
