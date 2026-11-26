---
title: Practice Set: Replay Before You Render
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-03-building-ui/practice-set
file: c8/module-2/lecture-03-building-ui/practice-set.html
lecture: 3
about: Practice set · Lecture 3 · Code track
taken: 2026-11-27
site_commit: 4fd0f0d
words: 792
---

# Replay before you render

One real user. Ten golden pairs. A chat running on your own machine.

Follows Lecture 3, Sat 26 Sep 2026.Post in the code track channel.

The brief

Write a spec for one real user with 10 golden pairs and a numeric verifier, replay one pair to derive the interface, then run that interface locally in Gradio and compare it with a vibe-coded version.

## 01 Why this exists

Aarav's status report was a proxy. The skill is not Gradio; it is deriving an interface from an output. In the lecture, 17 people voted for a search box and one follow-up question overturned it ([notes, section 09](https://100x-curriculum.vercel.app/c8/module-2/lecture-03-building-ui/notes#s09)). Run the same replay on your own user, where nobody hands you the answer.

## 02 Track A: your own problem (preferred) 0 of 6 ready

- Write the specObservation (no solution in it, readable by a stranger), North Star (6 months, a direction not a product), hypothesis with a number, a deadline and a stop rule, one named user with their designation, input, output.
- Collect 10 golden pairsThe exact text your user would type and the output that would solve their problem. From the user, not from your head. If you are the user, check them with two people like you.
- Write the verifierBaseline, threshold and the arithmetic, the way Aarav's was worked: 15 minutes to 5, 10 a day, 50 a week against a 1 hour bar. State what a failing output looks like in the same units.
- Replay one pairTake your best golden output and write the first follow-up your user would ask after reading it. Then pick search, form or chat, with the one-line reason the replay gave you.
- Build it in Gradio, locallyHello World first. Then the interface you picked, with an echo or placeholder process, and input and output types that match your spec.
- Vibe code the same interfaceAny tool you like. Then a three-line review: what each route gave you, and what the difference was.

## 03 Track B: Aarav's documents

Use the [discovery document](https://docs.google.com/document/d/1hmt3C81bok7wzrSx2nn1xEvJleeBbumnyQugXcklETg/edit?tab=t.1k1ewmgjta8l) and the [golden pairs](https://docs.google.com/document/d/1qg8zt7yHflGM7ojtnUBSPj2e_I3ACYapztGZQnzJa_c/edit?tab=t.0). Run the same loop with Aarav as the user and pair 1 (the Friday status report, about 3 hours) as your anchor. Two changes stop this from being a copy:

- **Write 3 new pairs yourself** for other repeated tasks Aarav could plausibly have, each with its own verifier.
- **Replay a different follow-up**, not "What does backtesting mean?". If your replay still lands on chat, say why in your own words.

## 04 Rules of the build

- **Gradio only.** No deployment yet; the office hour takes your local app to a link.
- **Predict before you run.** Write down your interface pick before the replay, and the error you expect before your first `python app.py`. Keep both, even when wrong.
- **Docs before chatbots.** Learn `gr.Interface` and `gr.ChatInterface` from the [Gradio documentation](https://gradio.app/docs). Ask an LLM only after you have read the relevant page.
- **AI is allowed, blind pasting is not.** You must be able to point at the input, the process and the output in every line of your first-principles version.
- **Log every error.** Message, cause, fix. Python not found and Gradio not installed count. The office hour reviews this log.
- **Mask, do not withhold.** Replace proprietary numbers with percentages or X, Y, Z, but share the spec.

The starting template:

```
import gradio as gr

def respond(message, history):
    return "You typed: " + message

gr.ChatInterface(fn=respond).launch()
```

## 05 What to submit 0 of 8 ready

- SpecObservation, North Star, hypothesis with a number and a stop rule, one named user with designation, input, output.
- Golden datasetAt least 10 input and output pairs, each input written as the user would type it. Track B: 3 new pairs of your own.
- VerifierBaseline, threshold, the arithmetic, and one example of an output that fails it.
- Replay noteYour pre-replay pick, the follow-up question, the final interface, and the one-line reason.
- ScreenshotsHello World and your chosen interface, both running on localhost on your machine.
- CodeYour app.py, with a comment marking input, process and output.
- Error logEvery error hit, with cause and fix.
- Three-line reviewVibe coded versus first principles: what each gave you, and the difference.

## 06 When you are stuck

Post everything in the code track channel. Stuck on installation: post the exact error message and what you already tried. First-time coders: pair up with someone else starting out and compare errors; one person's fix is often another's blocker.

## 07 After you submit

The next office hour reviews your specs and error logs live, then puts your local app on a shareable link.

Start from the output. The interface follows.
