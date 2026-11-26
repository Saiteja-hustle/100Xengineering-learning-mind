---
title: Lecture Notes: LLMs from First Principles
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/notes
file: c8/module-2/lecture-09-llms-from-first-principles/notes.html
lecture: 9
about: Post-read notes · Lecture 9
taken: 2026-11-27
site_commit: 4fd0f0d
words: 3036
---

# Verifiable means automatable

From a hallucinated track list to the question every job now has to answer. The model stayed closed tonight; the lecture was about where the line between rules and prediction sits.

## 01 Six weeks on one whiteboard

> Sketch: The Module 2 roadmap. What to build, week 0: North Star and Observation. Then how to build, weeks 1 to 8. AI system design: input, then three boxes, deterministic in weeks 1 to 4, probabilistic in weeks 4 to 8, human in the loop in weeks 8 to 12, then output. Under each, how it is verified: by a rule, same input same output; by judgement you can write down and hand to a stranger; not verifiable yet and expensive to get wrong.
>
> Caption: The module: what to build, then how. Each box is defined by how its output is verified.

- **UI** is the first interface: the screen a person sees and touches. It runs on the **client**, the browser or device in their hands.
- **Server** holds the business logic. For us, the diagnoser that turns a workflow into an automation plan for Aarav.
- **API** is the second interface: address, action, package, key. **Data** lives in files, then in a database.
- **All of that is orange:** deterministic, same input, same output.
- **One box is purple:** the LLM, GPT OSS on GroqCloud, called through an API like any other service. ChatGPT has the same ratio: a POST with the prompt, a status code back, and Postgres underneath at over a billion users.
- **Drawing this for a new problem is the HLD round.** A student interviewing at Anthropic was asked to design a web research agent: inputs, outputs, client, server, data, and where the LLM is actually needed. No code.

> Sketch: An orange dashed zone labelled deterministic holds client, server and data with SQL, joined by API arrows. The client runs the UI, the first interface. A purple dashed zone labelled probabilistic holds the LLM, joined to the server by an API arrow. Note: the orange system makes the model usable.
>
> Caption: Six weeks on one board, and one purple box.

> The model is the useful part. The orange system around it is what makes it usable.

## 02 Why the second mountain is steeper

- **A UI breaks where you can see it.** A model answers differently tomorrow, after an update, or for another user, and even its builders cannot fully say why.
- **Shifting answers are normal,** not a sign you broke something.
- **The most common mistake:** reaching for the LLM first, even for jobs it is bad at, like storing information.

> Start left of the line. Move a step into the purple box only when you cannot verify its output with rules. Given two equal solutions, the rule-based one wins: reproducible, cheaper, predictable at scale.

## 03 Input and output of the bare model

> Sketch: Input: text. An arrow into a dashed process box holding the LLM, GPT OSS 120B. An arrow out to output: text. Below: checked live in the Groq playground.
>
> Caption: Zoom into the purple box.

- **Same framing as the UI and the API:** input, process, output.
- **The chat said tokens, vectors, embeddings, prompts.** Each one got the same request: define it in one line a peer can follow. A term you cannot unpack hides the mechanism. Embeddings are not what you hand the model.
- **The answer we could check live:** open GPT OSS 120B in the Groq playground, type text, get text back. **Text in, text out.** Some models take images and audio; for our reference model, this is the verified truth, and we build from verified truth.

## 04 The query that broke it

> Which track should I choose in 100x Engineers cohort?

- **The shape was right.** A decision framework, assessment questions, a mapping from answers to tracks, a checklist. Close to what a good mentor would give.
- **The data was wrong.** Front-end, back-end, full-stack, data and ML, DevOps, product, security. None of them exist.
- **The real choice has two axes.** A career track (entrepreneurship or career acceleration, set by your North Star) and an execution path (code or no-code, set by your background).
- **We fixed the constraint:** one answer, no follow-up questions. Under that, an assessment framework is the right template.
- **Right template, wrong data: hallucination.** It is why this model, as is, cannot be the career coach on the 100x website.

> Sketch: Input: which track should I choose in 100x Engineers cohort? The output is a long page: a self-assessment framework, ticked, and a list of tracks. The tracks it recommended, all struck through: front-end, back-end, full-stack, data and ML, DevOps, product, security. Missing data caused the hallucination. The real choice has two axes: career track, entrepreneurship or career acceleration, and execution path, code or no-code.
>
> Caption: Right template, wrong data.

## 05 Can the orange box fix it?

Satyaki's proposal, tested step by step against the line:

> Sketch: Satyaki's proposal. An orange zone with client, server and data, and a purple zone with the LLM. Steps: 1, collect info about the cohort with a scraper, orange. 2, store it as a JSON or Markdown file, orange. 3, a system prompt telling the model to read the file before answering, purple, only an LLM can read it. 4, return the output, both. One purple step makes the system probabilistic.
>
> Caption: Steps 1 and 2 are orange. Step 3 only works with an LLM, and step 4 inherits it.

- **The design was not wrong. The procedure is the point.** Write the solution as steps, place each step on one side of the line. If any step only works with an LLM, the system is probabilistic whether you meant it or not.
- **Kandarp, in chat:** if you cannot write the verifier, you cannot build the system.
- **Sampreet:** if you do not know what the right answer looks like, find a domain expert before you build.

## 06 The deterministic answer already existed

> Sketch: Input: which track should I choose? An orange zone with client, server and data. The server fetches from the data store, and the output is a template: the assessment, track data, and a decision-making framework. One API call, one template, the right answer every time.
>
> Caption: One API call, one template.

- **Define the template:** how the assessment works, the tracks that actually exist, and a decision framework (this North Star and this background, choose this).
- **Fetch the track data from the database** that powers the curriculum, not the website. The website updates slowly; the database is current. One API call, one template, the right answer every time.
- **Cohort 1 did exactly this.** No team, no credits: each recurring question got its own decision framework as a plain HTML page. Test it with five real users, as Assignment 1 taught. If they can decide from it, it works.
- **Steps are a process; anyone can copy them.** Knowing which side of the line a problem falls on before you design is intuition. Learnable, not teachable. Run it on 30 problem statements over 30 days and it becomes subconscious.

## 07 Where rules run out

> Sketch: Input: when will I get a job? Answer requires human judgment, drawn as a person. It depends on who you are, what you can actually do, the role you want, and the job market. No database holds it, yet a mentor who has watched many students can estimate it.
>
> Caption: Where rules run out.

- **Same student, now on the code track.** The question came from a real test of an AI assistant in Cohort 6.
- **No database holds the answer, no template produces it.** It depends on who you are, what you can actually do, the role you want, and the market. Some rule will always be missing.
- **A 100x mentor can still estimate it,** because they have watched many students make the journey and formed a judgment.
- **Verification by rule:** 1 + 2 is always 3. You can use an LLM; you do not need one.
- **Verification by judgment:** whether a customer deserves a refund (from Lecture 1). Grey areas, settled by patterns an experienced support executive learned from past cases. When the check needs judgment, a probabilistic system belongs in the design.

> Sketch: Two panels. Verification by rule: an app that adds two numbers. 1 plus 2 is 3, 2 plus 2 is 4, 3 plus 2 is 5. An LLM is optional. Verification by judgment: should this customer get a refund? Grey areas, settled by an experienced support executive's past cases. A golden dataset of ideal input and output pairs. A probabilistic system belongs here.
>
> Caption: Verification by rule, verification by judgment.

## 08 Can a machine learn judgment?

Humans form judgment from experience. For a machine, the equivalent is data. The room's answers:

- **Past data** (Anupama and many others). Necessary. Every FAQ ever answered at 100x is not enough on its own.
- **Data alone breaks down** (Varun). Context bloats and models hallucinate more as it grows. Maybe LLMs guide judgment rather than make it.
- **Decision theory** (Prateek). Fuzzy multi-criteria decision-making: gather human judgment through surveys, pairwise comparisons and linguistic scales, then turn it into rules. Works for one category of problem, not all.
- **A human in the loop** (Satyaki). A person checks the machine's judgment against theirs and corrects it over time.
- **Reward and punishment** (Samarth). The right instinct, but you cannot deny a machine a salary. What a reward looks like to a model is open for the coming weeks.

> It depends, on two things in a fixed order. Swasti and Mustafa got there first: verification first, data second.

- **Mountains of data, no way to tell right from wrong:** the model cannot learn.
- **A perfect verifier, no examples:** it cannot learn either. A person who knows the rules still needs worked examples to build intuition.

> Sketch: Can a machine learn judgment? It depends on two things in order. First, how verifiable is the task? Second, how much data do we have? If yes, what do we need: a verifier and data. Data without a verifier teaches nothing; a verifier without data has nothing to teach.
>
> Caption: Verifier first, data second.

## 09 The Verifier's Rule, revisited

- **From the first lecture:** [Jason Wei on the asymmetry of verification](https://www.jasonwei.net/blog/asymmetry-of-verification-and-verifiers-law). It is now the guiding rule for the probabilistic half.
- **In one line:** the ease of training AI on a task is proportional to how verifiable the task is. Every task that is possible to solve and easy to verify will be solved by AI.
- **The benchmarks show it.** Graduate STEM exams and competition maths have a correct answer for every question, and decades of past papers. Models ace them.
- **So read benchmarks with care.** Acing a verifiable test with enough examples shows the rule working, not general intelligence.

> If you can verify a task and the data exists or can be collected, a machine can learn it.

## 10 Aarav's Monday, task by task

- **Monday:** email (urgent tickets, feedback, holidays), then Jira, then Slack and a handful of other apps.
- **From Jira, the top item:** a presentation for upper management on what the company can do next quarter to cut spend and improve the P&L.
- **An atomic task** is specific enough that he can be held accountable for it. "Help my company grow" is not one.

> Sketch: Aarav opens email, Jira and Slack on Monday. His to-do: 1, collect last quarter's data; 2, research pricing trends; 3, generate the presentation. Can it be verified? Yes: total sales minus Q1 and Q2 equals Q3, a rule. Yes: North Star cost saved, seen between Q3 and Q4, judgment. Yes: against the data and the research. Below, the exercise grid: tasks, verifier, data.
>
> Caption: Aarav's Monday, and the exercise grid.

| Aarav's task | How it is verified | Verdict |
| --- | --- | --- |
| Collect last quarter's data from Databricks and other tools | Rule. Total sales minus Q1 and Q2 must equal the Q3 figure collected. The output matches the expected schema. | Verifiable by rule |
| Research current pricing trends | Judgment. No rule says what to research or when to stop. But his manager already verifies it at appraisal, and the outcome it serves (cost saved) shows up in the P&L between Q3 and Q4. | Verifiable by judgment and outcome |
| Generate the presentation | Checked against the data collected and the research conclusions. | Verifiable |

- **All three are verifiable,** and they are most of what Aarav is paid for outside meetings.
- **A task becomes verifiable the moment its outcome is clear.** The only time you cannot write a verifier is when you do not know what the task is for. That is why the North Star exercise opened the cohort.

## 11 Verifiable today, automatable tomorrow

- **Verifiable is not automated, yet.** Some tasks have the data, some not yet. When the data arrives, and labs are working on exactly that, they become automatable.
- **Not a doomsday lecture.** It changes what upskilling means. Ten lectures on neural networks change nothing if your tasks are the ones a lab can verify and buy data for. The useful question is which part of your work is not easily verifiable, and how to spend more time there.
- **Karpathy's jagged edge.** GPT-4 to GPT-5: the skills that jumped (maths, reading, writing, knowledge) are the verifiable ones.
- **Anthropic's jobs as bundles of tasks, with a nurse.** Ordering ward supplies: automated (the list and invoice make it easy to verify). Monitoring patients, discharge instructions, shift plans: augmented. Helping a patient bathe: human. Automated is orange, augmented is purple.
- **If more than 80% of your week sits in the automated band,** use this module to shift it.

> Sketch: A bar: the verifiable part of a job is waiting only on data; the rest is yours. Below, a nurse's job as a bundle of tasks. Automated: order ward supplies. Augmented: monitor patients, discharge instructions, shift plans. Human: help a patient bathe.
>
> Caption: Verifiable work waits only on data, and a nurse's job as a bundle of tasks.

> Before someone else automates your job, verify it yourself.

## 12 Data is bigger than you think

- **A verifier is not automation next quarter.** How long a task has left depends on how much data it takes to make a model reliable at it.
- **For scale:** [FineWeb](https://huggingface.co/datasets/HuggingFaceFW/fineweb), a public web crawl, is 44 TB and 15 trillion tokens (words turned into numbers). Roughly the floor for testing even a small language model. GPT-class and Claude-class models use 10 to 100 times more.
- **To experiment tonight,** use an open-source model, ideally locally, not a hosted proprietary one (the reason comes in a later session). The instructor's go-to: Qwen 3.5 on [Ollama](https://ollama.com). Needs 6 to 7 GB, runs on a 16 GB laptop, works from Claude Code, OpenCode, Hermes or any terminal tool.

## 13 From the chat, and where this goes

- **"Can parts of a research task be deterministic, like which accounts to search?"** (Abhishek) Yes. Most real tasks are a mix. Start deterministic; move a step to purple only when rules cannot verify it.
- **The next four weeks:** a task from your own job, its verification criteria, its data, then a model built or trained for it (the route depends on the task). Context, harness and behaviour along the way. The finish line is a model evaluated on your own job.
- **Tomorrow:** connecting the model to tools, with tool calling. The weekend build series starts now too.

**Words from this lecture**

- **Deterministic system**: Rule-based. The same input always gives the same output. The orange box.
- **Probabilistic system**: Prediction-based. The same input can give different outputs. The purple box.
- **HLD round**: The whiteboard interview: design a system from a problem statement, no code.
- **Hallucination**: A response with the right shape and the wrong data.
- **System prompt**: An instruction only an LLM can act on. Its presence makes a step purple.
- **Verification by rule**: The output can be checked by writing rules, like 1 + 2 = 3.
- **Verification by judgment**: The check needs experience, like a refund decision or a pricing strategy.
- **Verifier's Rule**: How easy a task is to train AI on is proportional to how verifiable it is.
- **Atomic task**: A unit of work specific enough that you can be held accountable for it.
- **Jagged edge**: AI capability rises unevenly, fastest where outputs are easiest to verify.
- **Tokens**: Words turned into numbers. The unit models are trained and measured in.

## 14 Before the practice set

> Sketch: Six cards. Predict: your guess for the verifiable share, written first. Log the week: every atomic task, from your calendar. Done right when: what makes each task count as done, and whether it moves your North Star. Verifier: the rule, or the judge and the signal. Bucket and data: automate, augment or human, and where the examples live. Rules: your week, not an LLM's; it's subjective is not a verifier.
>
> Caption: Your turn.

All of it is in the [practice set](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/practice-set). Sections 05, 08 and 10 above are the ones to reread first. Lecture 10 adds one step to the same sheet: [test one task](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/practice-set#s04).

Keep this

An LLM earns its place only where the output cannot be checked by a rule and needs judgment. Whether a machine can learn that judgment depends on two things, in this order: can you verify the output, and do you have the data. Run that test on every task in your own job and you will know which parts are about to be automated, and which stay yours.
