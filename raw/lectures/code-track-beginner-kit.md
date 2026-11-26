---
title: First-Time Coder Kit
page: https://100x-curriculum.vercel.app/c8/beginner-kit
file: c8/beginner-kit.html
about: Beginner resources · Companion to the office hour guide · Code track
taken: 2026-11-27
site_commit: 4fd0f0d
words: 912
---

# First-Time Coder Kit

Every link and command mentioned in the lecture and office hour, with one line on what it is for.

1 October 2026Cohort 8 · Module 2

How to use this

Install only what section 1 lists. Read section 2 once. Keep section 3 open while you type. Everything else is optional until a lecture points you at it.

Your machine

Commands below switch to match

## 1 Install These (and nothing else tonight)

The language

#### [Python 3](https://www.python.org/downloads/)

The official page detects your OS. Windows: tick Add Python to PATH.Mac: run the installer through.

The IDE · pick one only

#### [VS Code](https://code.visualstudio.com/download)

Free. The default if unsure.

Alternatives: [Google Antigravity](https://antigravity.google/download), free with generous limits · [Cursor](https://cursor.com/download), paid plan needed for its models, fine if you already have it.

The library

#### Gradio

Draws the chat or form interface. Installed from the terminal, not downloaded ([docs](https://www.gradio.app/guides/quickstart)).

pip install gradio

pip3 install gradio

## 2 Read or Watch Once

| Resource | What it gives you |
| --- | --- |
| Post-read notes, Live Lecture 03: The First Interface LMS link | Why an interface exists, and the input, process, output frame every later lecture reuses. |
| [Post-read notes, Live Lecture 04: Building UI](https://100x-curriculum.vercel.app/c8/building-ui-notes) | The derivation of Aarav's interface and the first Gradio code. Sections 12, 13 and 16 are the setup sections. |
| [Practice Set: Replay Before You Render](https://100x-curriculum.vercel.app/c8/practice-set) | The exercise this office hour was built on. Track A and Track B are defined here. |
| [Aarav discovery document](https://docs.google.com/document/d/1hmt3C81bok7wzrSx2nn1xEvJleeBbumnyQugXcklETg/edit?tab=t.1k1ewmgjta8l) (from the lecture) | The Track B starting point. Replace Aarav with yourself. |
| [Golden pair template](https://docs.google.com/document/d/1qg8zt7yHflGM7ojtnUBSPj2e_I3ACYapztGZQnzJa_c/edit?tab=t.0) (from the lecture) | The format for input, output and verification plan. |
| [Big Binary Python prerequisite](https://courses.bigbinaryacademy.com/learn-python/) | Python syntax: variables, functions, if, return. Do it if the template was hard to read. |
| [Gradio quickstart](https://www.gradio.app/guides/quickstart) | The official two-minute version of Hello World with gr.Interface. |
| [Gradio chatbot guide](https://www.gradio.app/guides/creating-a-chatbot-fast) | gr.ChatInterface explained: the interface the template uses. |
| Curriculum map: [100x-curriculum.vercel.app](https://100x-curriculum.vercel.app/) | Where you are. Node 3 of the deterministic section. |

## 3 Commands You Will Type

| Command | What it does | When |
| --- | --- | --- |
| python --versionpython3 --version | Prints the installed Python version | Tick 1. If not recognised: reinstall with Add Python to PATH.If python3 is not found, try python. |
| pip install gradiopip3 install gradio | Downloads Gradio and what it depends on | Tick 4. pip3 if pip is not found. |
| python -m pip install gradiopython3 -m pip install gradio | Same install, forced to use the Python you run | When you see `No module named gradio` |
| python app.pypython3 app.py | Runs your file and prints the local URL | Tick 5, and every time you change the file |
| `Ctrl`+`C` (in the terminal) | Stops the running app | Before running again, and when you see `Address already in use` |

## 4 Words You Will Meet

**Terminal**Where you type commands: Command Prompt or PowerShell on Windows, Terminal on Mac, or View, Terminal inside your IDE.

**IDE**A notepad for code that can also run it and show errors. VS Code is one.

**pip**Python's installer. pip install X fetches library X from the internet.

**Library**Code someone else wrote that you import. Gradio is a library.

**import**The line at the top of a file that loads a library. import gradio as gr lets you write gr.ChatInterface.

**def**Defines a function: a named block of code that takes inputs and returns an output.

**return**Hands the output back. The function stops at the first return it reaches.

**if**Runs the next indented lines only when the condition is true.

**String**Text inside quotes. GOLDEN_INPUT is a string.

**Variable**A name that holds a value. GOLDEN_OUTPUT is a variable holding a string.

**localhost**Your own computer, as a web address: http://127.0.0.1:7860.

**Port**The number after the colon. 7860 is Gradio's default.

**Traceback**Python's error report. Read the last line first; it names the error.

## 5 Deploy Links (when you are ready, not before)

Shown in the office hour

#### Hugging Face Spaces

[Sign up](https://huggingface.co/join) · [new Space](https://huggingface.co/new-space) · [Gradio on Spaces docs](https://huggingface.co/docs/hub/spaces-sdks-gradio)

Free ZeroGPU, two Spaces, account must be 30 days old. Create the account today.

## 6 Optional, From the Session

- **DHH, Rails World 2026 opening keynote** [watch](https://www.youtube.com/watch?v=vDjW_dRyKXY). Why the person who built Ruby on Rails now writes 3% Ruby.
- **Sridev's webinar on video generation with Opus 5.5** recording. Optional. Relevant if your output is video.
- **Siddhant's essay on language as the interface** link. To be shared when ready.

## 7 Where to Get Unstuck

| Situation | Do this |
| --- | --- |
| Setup or template error, under 20 minutes in | Read the last line of the traceback, check [the error table in the guide](https://100x-curriculum.vercel.app/c8/office-hour-guide#s09), try the fix once |
| Same error after 20 minutes | Post in the code track channel channel link: exact error, what you tried, screenshot. [Help-post builder](https://100x-curriculum.vercel.app/c8/tick-list#s06). |
| Not sure if your spec is right | Post it in the code track channel; Siddhant picks examples from there |
| North Star or observation question | Support ticket on Discord |
| You fixed something | Reply in the thread. Your fix is someone else's blocker. |

Install section 1. Read section 2. Keep section 3 open.Companions: [office hour guide](https://100x-curriculum.vercel.app/c8/office-hour-guide) · [checklist](https://100x-curriculum.vercel.app/c8/tick-list)
