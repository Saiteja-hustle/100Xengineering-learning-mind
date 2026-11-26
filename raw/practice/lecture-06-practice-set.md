---
title: Practice Set: Databases and Domain Modelling
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/practice-set
file: c8/module-2/lecture-06-databases-and-domain-modelling/practice-set.html
lecture: 6
about: Practice set · Lecture 6 · Databases and domain modelling
taken: 2026-11-27
site_commit: 4fd0f0d
words: 604
---

# Draw your app's HLD

Every box, where it lives, and the calls between them. Then fill its storage box in the Modelling Lab.

Due before the office hour, Thu 15 Oct, 8:30 pm IST.

The brief

Draw the high-level design of your own app: every box, whose machine it lives on, and the API calls between them. Then decide what goes in its storage box by playing the Modelling Lab, first for Aarav and then for your app. Four things to post, below.

## 01 What to Submit 0 of 4 ready

- 1. Your HLD, storage box filled with your tablesA photo or screenshot. Earned in Draw yours.
- 2. Aarav's modelScreenshot the board with no dashed pieces. [Lab Level 5](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab#s5) ticks this when you beat it.
- 3. The Arena at 6 / 6Screenshot of the briefs with their stars. [Lab Level 6](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab#s6) ticks this at 6 / 6.
- 4. Your modelYour picture and "Copy my blueprint as text". [Lab Level 7](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab#s7) ticks this when you finish it.

Post all four in the Discord assignments channel before Thu 15 Oct, 8:30 pm IST. Bring your HLD to the office hour. Stuck in the lab? See [troubleshooting](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/troubleshooting).

## 02 Draw Yours

The same picture for your Assignment 1 app. No app yet? Draw Aarav's from memory. Paper or any drawing app.

- **The user:** input in, output out
- **An icon and a number for each piece:** laptop, browser, UI, server, endpoint, storage, LLM
- **A dashed zone per machine:** the user's, yours, or someone else's, and why each box lives there
- **Every arrow is an API call:** its address in the box it reaches, and where the key lives
- **Storage:** a file on your server. What goes in the file?

> What is worth storing?

Aarav's HLD, as drawn in class, for reference:

> Sketch: High-level design of Aarav's app in three zones. Aarav's machine: his laptop (1), Chrome (2) and the UI (3), where he types his workflow in and reads the plan out. Your server (4), with the endpoint POST /diagnose (5) on it, the Groq key, and storage (7): a file, memory.txt, with save and fetch arrows. Groq's machine: a GPU, the endpoint POST /chat/completions (6) and the model gpt-oss-120b, which is 14 files, 65 GB. An API arrow pair joins the UI and your server, and another joins your server and Groq. Underneath: anyone can read and the user can wipe what is on his machine; only you can reach your server; Groq's machine is rented because the model is too big to host.
>
> Caption: Numbers name the pieces, so you can say "5 calls 6". Dashed zones show whose machine each piece runs on. Arrows are API calls: address, action, key, package.

## 03 Fill the Box in the Modelling Lab

The lab splits the question into three: what are the things worth storing? what does each have? how do they connect? Answer them for Aarav in Levels 1 to 5, then for your app in Level 7. Your tables are what go in the file.

[Open the Modelling Lab](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab)

## 04 Rules

- Write a line before every reveal in the lab, and keep it even when the reveal disagrees.
- Questions before tables. A column no question needs is not worth storing.
- Pointers go on the many side. A list in a cell means a missing table.
- History is a row, not a cell.
- Ask an LLM to explain, not to model for you.

Decide what is worth storing before you pick where to store it.
