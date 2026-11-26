---
title: Lecture Notes: Orientation and State of AI 2026
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-01-orientation/notes
file: c8/module-2/lecture-01-orientation/notes.html
lecture: 1
about: Post-read notes · Lecture 1
taken: 2026-11-27
site_commit: 4fd0f0d
words: 2701
---

# The verifier is the job

From a failed project in 2023 to the three boxes that organise the next eight weeks. One story, four fixes that failed, two reports, the money, then a game that derived the module. Come back to sections 08 to 12 before you build anything.

Sat 19 Sep 2026Instructor: Siddhant GoswamiBoth tracks

## 01 Where we stood: week 0, two of three done

> Sketch: Assignment 1 in three steps: observation found, ticked; discovery run, ticked; MVP plan, still to do. 21 days, counting from the workshop.
>
> Caption: Week 0, "what to build", picked up where the workshop left it.

- **56 unique industries in the room.** That is the design constraint: "what to build" cannot be taught as a lecture, only learned through exercises.
- **A hand raise:** most had found an observation and run discovery. The plan was still to generate.

## 02 One sentence from an editor, 2023

> Sketch: A bar chart of time saved. The CEO's bar is 10 percent of P&L, drawn as a green dashed line. The project achieved 2 percent after eight months. Below, the editor's sentence: this is good, but I still have to spend my time on it.
>
> Caption: About 8 points under target. The CEO and the editors were both right.

- **The client.** A publicly traded media company, the world's third largest newspaper by distribution, tens of thousands of editors. December 2022, a month after ChatGPT.
- **The brief, fuzzy by design.** Walk the floor, find what AI can do, build it, give us a number. Metric: time saved. Threshold: double-digit impact on the P&L.
- **Eight months.** An internal Perplexity on GPT-3.5 for research, and an editing workflow that turned research into an exact 200-word column.
- **Result: 2%.** The CEO said it was not significant. The editors said the sentence above.

## 03 The room diagnoses it

> Sketch: Three diagnoses from the chat, each marked true: wrong metric, it must land on the P&L; incomplete brief, the norm, completing it is the skill; stakeholders, top and ground saw different problems. None was the load-bearing failure.
>
> Caption: A patient describes symptoms; the doctor diagnoses. CEOs give incomplete briefs because they are time-poor and vendor-rich.

- **Wrong metric** (Vineet, Shubham). Work that neither saves cost nor raises revenue does not get paid for.
- **Incomplete problem statement** (Purna, Satyaki). True, and normal. Completing it is the skill.
- **Real stakeholders, bottom-up adoption** (Krishnan, Arjit Gupta). Both landed.

## 04 Killing the four easy answers

> Sketch: Four easy answers crossed out, each with its reason. A better model: benchmarks saturate, 2 would become 5, not 20. Better prompts: the editors could not state the instruction. More data: the fine-tune did worse, catastrophic forgetting. More time: more output at the same standard.
>
> Caption: Each fix was real. None sat where the failure was.

- **A better model.** SWE-bench Verified went from about 60% to near 100% in a year (Stanford HAI AI Index 2026), yet engineering hiring rose and FDE roles grew about 1,000%. A benchmark measures a task, not a job.
- **Better prompts.** A prompt encodes an instruction. The editors could not state theirs: a good front page is "attention grabbing", "relatable". Ask a marketer of ten years what makes a good hook: "It should stop the scroll." Expertise settles into the subconscious.
- **More data.** Month eight: fine-tune on years of published articles. It performed worse. Full fine-tuning rewrites the weights where old knowledge lived; a new behaviour costs an old one. That is **catastrophic forgetting**, covered in the fine-tuning lecture.
- **More time.** Time without a standard produces more output at the same standard.

## 05 What was actually missing

> Sketch: An editor with a thought bubble: what is a good article, never written down. On the right, two bars of about equal length: writing it yourself, and checking the AI draft. About the same time, so writing it yourself is rational.
>
> Caption: The workflows were fine. Judgment was the bottleneck, and judgment had no written form.

- **Only the editors knew what a good article looked like,** and nobody had written it down. They lacked the vocabulary; the instructor, who had never published one, was the least qualified to write it.
- **So checking cost as much as writing.** A 200 to 500 word article checked for mistakes and facts is, by the end, an article written.

> The Verifier's Law: if you cannot write the verifier, you cannot build the system, and you cannot claim the capability.

That is why domain expertise is valuable in 2026: the expert is the only source of the verifier.

## 06 Same failure at scale: two reports

> Sketch: A line chart from 2025 to 2026. Model capability, in purple, climbs from about 60 percent on SWE-bench to near 100. EBIT impact, in coral, stays flat at 37 percent of organisations reporting any.
>
> Caption: Capability climbs; enterprise EBIT stays flat.

| Source | Finding |
| --- | --- |
| McKinsey, The State of AI 2026 (25 Aug 2026, 1,719 respondents) | 80% say AI improved their own productivity. 37% report any positive EBIT contribution, flat on 2025. 6% are high performers (5%+ of EBIT from AI), also flat. |
| Stanford HAI, AI Index 2026 | SWE-bench Verified about 60% to near 100%. 88% of organisations have adopted AI. US private AI investment $285.9B in 2025. Agent deployment across business functions still in single digits. |

## 07 Follow the money

> Sketch: A timeline of 2026. April to May, Google Cloud: FDE roles across 8 countries. 4 May, Anthropic's Ode: 1.5 billion dollars, about 100 engineers. 11 May, OpenAI: 4 billion plus, about 150 FDEs. September, Accenture and Google: up to 1,000 FDEs. Over 5.5 billion dollars in one quarter, on people, not models.
>
> Caption: Five such units in under four months, all paying for engineers inside enterprises.

- **The 6% who captured value** built Claude Code, Cursor, Lovable, Codex. In every case engineers who knew what good code looks like had written it down, so the model could tell right from wrong and the loop ran fast. No secret sauce; a written verifier.
- **4 May.** Anthropic with Blackstone, Hellman & Friedman and Goldman Sachs forms a $1.5B services firm, later named Ode. Goldman: having the model alone does not change how you operate.
- **11 May.** OpenAI launches a deployment company, $4B+ from 19 investors, about 150 FDEs on day one. Its CTO: never a greater gap between what models can do and what enterprises use them for.
- **April to May.** Google Cloud's Thomas Kurian: the era of the pilot is over.
- **September.** Accenture and Google Cloud, up to 1,000 FDEs for Gemini Enterprise. The fifth such unit in under four months.

> It is not a technology problem. Most experts have never written down how they judge, so every output routes through them.

## 08 What a verifier looks like: Ogilvy in 15 criteria

> Sketch: A loop. The model writes a draft. Your verifier, 15 Ogilvy criteria, scores it. If the score is not 100, improve and re-score, back to the model. If it is, ship. A model with tools in a loop against a success condition is an agent.
>
> Caption: Loop engineering: verifier, threshold, improve, re-score, stop.

- **A verifier is a written judgment of how you judge something.** In 1959 David Ogilvy wrote the Rolls-Royce headline still called the best: *At 60 miles an hour the loudest noise in this new Rolls-Royce comes from the electric clock.* In 1983 he wrote down every rule behind how he judged copy. That book is why Ogilvy & Mather runs without him.
- **Compressed into one prompt.** For the first 100x website: score the copy out of 100 on 15 Ogilvy-inspired criteria (positioning, unique benefit, headline, reader focus, tone, simple language, evidence, emotion, story and more). A dead expert's judgment, still useful.
- **Then loop it.** Give the verifier, set the threshold, and let the model score, improve and re-score until it gets there. That is an **agent**; designing the loop is **loop engineering**.

> Do not ask the LLM to write your verifier. It returns the average of every expert, and the same slop anyone gets. Start with the task in your own job where you spend the most time judging.

## 09 The verify game, round one: an app that adds two numbers

> Sketch: Input, two numbers; process, add; output, the sum. Below, the golden dataset: 1 plus 2 gives 3, 3 plus 2 gives 5. Anyone who can read can verify.
>
> Caption: No calculator allowed. Know the process, define the input and output, write the ideal pairs.

- **The rule of the game:** write a criterion you could hand to a stranger or a model so they can verify the thing without you.
- **Know the process yourself.** You cannot verify addition unless you know what it is. Expertise is the precondition.
- **Define the input** (two numbers, not a cat and a dog) and **the output** (the sum, every time).
- **Write ideal input-output pairs.** That set has a name: the **golden dataset**. Every ML engineer at the labs has built one.
- **Input, process, output** will be asked in every lecture from here. Most blocked questions are blocked because one of the three is unclear.

## 10 Round two: has someone cleared the high school exam?

> Sketch: Two inputs: X, the pass mark, 33 percent; Y, the score, 80 percent. Process: is Y at least X? Output: yes. The threshold changes by board; the rule does not.
>
> Caption: Neha's answer, as it went on the board. Another rule-based verifier.

## 11 Round three: a million-dollar refund

> Sketch: The rule: if the cost of issues Y exceeds the car's cost X, refund. A coral question underneath: who supplies Y, and was it engineered a day before the warranty ended? On the right, a support executive with ten years of refunds, accountable if wrong, asked whether the story smells right. The output is binary: yes or no.
>
> Caption: A rule cannot verify this. Judgment can.

- **The case.** Should a Rolls-Royce customer get a refund? About 7.5 crore in India, close to a million dollars. The output is yes or no.
- **Varun's rule.** Inputs: the car's cost X and the cost of issues within warranty Y. If Y exceeds X, refund. Same shape as the exam rule.
- **The counter.** The comparison is trivial; getting the numbers is the work. Shipped as written, the rule can be gamed.
- **Judgment-based verification.** Before the final output, ask a support executive who has done refunds for ten years and answers for mistakes. Same input, different output depending on whether the story smells right.
- **Judgment has two sources:** a human, or an artificial one. Some transfers from human to model once written down, as Ogilvy's did. Some does not.

## 12 The three boxes: the next eight weeks

> Sketch: Three rounds, three labels. Verifiable by a rule: deterministic, weeks 1 to 4. By judgment: probabilistic, weeks 4 to 8. By nothing yet: human in the loop, the last 4 weeks. Together they are AI system design, turning week 0's inputs into outputs that get the job done.
>
> Caption: Every lecture from here is one box, or the bridge between two.

| Verifiable by | System | What we build with |
| --- | --- | --- |
| A rule | Deterministic | Python on the code track; a visual builder with Rahul on no-code. Interfaces, APIs, UIs, databases, connected to LLMs. |
| Judgment | Probabilistic | LLM deep dive. Verifiers as prompts and eval criteria. MCP, RAG, fine-tuning. |
| Nothing yet | Human in the loop | Agents, artificial and human, and a process for finding which tasks do not transfer. |

> Ask this every time: how do I verify whether this output is correct? No answer, no build.

## 13 From the Q&A

> Sketch: Your rule in English goes to an LLM, which writes Python, the code. Your golden pairs become the unit tests that check the code. The compiler catches syntax, not misread judgment.
>
> Caption: Writing code may no longer be the job. Reviewing it is.

- **Why agents and Python, if a script would do?** (Varun) For a fixed process with a fixed verifier, state the rule and let the LLM write the Python. Then: how do you verify the translation? Ambiguity becomes a bug, and unreliable things do not reach production. To verify the code you must read the language. That is the case against vibe coding: if an app costs no effort, a billion people can build it.
- **Deterministic MVP first?** (Neha) Yes. You control everything in a deterministic system. Nobody, the labs included, controls a probabilistic output, only its distribution. One of the busiest teams at OpenAI builds no product and writes evals.
- **Does no-code skip the logic?** (Nishant) No. Combined lectures carry the principles; Rahul's sessions carry the same logic. Code is paying upfront for control, like owning a car instead of renting.
- **Which tool for a second brain?** (Devang) No tool recommendation, on principle. Bring the observation, the North Star and how success is measured; the tool follows.
- **Already built something?** (Jagdeep) Run the exercise on it anyway: observation, hypothesis, what was built. Track switching (Arjit) goes to Rahul at the no-code orientation.

## 14 What to do next

1. **Finish Assignment 1 step three.** Generate the plan and publish your MVP tracker. Due Fri 9 Oct. No observation worth building? Look at what you live now: your job, your peers, this cohort's routine.
2. **Name your high-judgment task.** Where you spend the most time judging rather than doing. One line: input, process, output.
3. **Write three golden pairs by hand.** Three inputs with outputs you would accept, plus one you would reject and why. No LLM in this step.
4. **Run the stranger test.** Hand the pairs and the rule to someone outside your field. If they cannot verify an output without asking you, it is not a verifier yet.

References from the room: McKinsey, *The State of AI 2026*; Stanford HAI, *AI Index 2026*; David Ogilvy, *Ogilvy on Advertising* (1983), read for the principles; OpenCode, an open-source alternative to Claude Code.

**Words from this lecture**

- **Verifier**: A written judgment of how you decide an output is good, usable by a stranger or a model without you.
- **The Verifier's Law**: If you cannot write the verifier, you cannot build the system, and you cannot claim the capability.
- **Input, process, output**: The first principle of building anything.
- **Golden dataset**: Your ideal input-output pairs, written down. Test set for a rule; unit tests for the code.
- **Rule-based verification**: Same input, same output, checkable by anyone who can read the rule.
- **Judgment-based verification**: Writable and handable, but the output may vary for the same input.
- **Deterministic system**: Verifiable by a rule.
- **Probabilistic system**: Output varies for the same input; LLMs. You control the input, never the output.
- **Human in the loop**: Where judgment cannot be articulated, so cannot transfer to a model.
- **Agent**: A model doing a job with tools, in a loop, against a defined success condition.
- **Loop engineering**: Designing that loop: verifier, threshold, improve, re-score, stop.
- **Catastrophic forgetting**: Full fine-tuning overwrites weights holding prior knowledge.
- **FDE**: Forward-deployed engineer: placed inside an enterprise to close the capability-to-value gap.

Keep this

The gap between what models can do and what businesses earn from them is not a capability gap. It is a verifier gap. If you cannot write down how you judge an output well enough that a stranger, or a model, could apply it, you cannot build a system for that task. Every lecture from here is one of three boxes: verifiable by a rule, by judgment, or not at all.
