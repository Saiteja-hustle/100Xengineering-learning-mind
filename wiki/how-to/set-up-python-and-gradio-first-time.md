---
title: Set up Python and Gradio as a first-time coder
summary: Install Python and an IDE, make app.py, pip install gradio, run Hello World on localhost port 7860, then the chat template. Code track, Building UI.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Set up Python and Gradio as a first-time coder

Four parts stand between you and a working app: Python, an IDE, one folder with one file, and two commands. [Office hour guide, 07](../../raw/lectures/code-track-office-hour-guide.md#07-the-setup-four-things)

## Before you start

- Write the spec first; the order is spec, setup, template, link. [Checklist](../../raw/lectures/code-track-tick-list.md#the-checklist)

## Steps

1. Install Python from python.org/downloads. Windows: tick "Add Python to PATH" before clicking Install. Mac: run the installer through. [Office hour guide, 07](../../raw/lectures/code-track-office-hour-guide.md#07-the-setup-four-things)
2. Test it: type `python --version` (Mac: `python3 --version`) in a terminal; a version number is your tick. [Checklist, 2](../../raw/lectures/code-track-tick-list.md#2-stage-1-setup-six-ticks)
3. Install one IDE: VS Code is free, Google Antigravity is free with generous limits, Cursor needs a paid plan for its models. Unsure: take VS Code. [Office hour guide, 07](../../raw/lectures/code-track-office-hour-guide.md#07-the-setup-four-things)
4. Make a folder (for example `100x test` on the desktop), open it with File, Open Folder, and create `app.py` inside it. [Office hour guide, 07](../../raw/lectures/code-track-office-hour-guide.md#07-the-setup-four-things)
5. Paste the Hello World from the Gradio quickstart, so the first thing you debug is your setup and not your logic. [Office hour guide, 07](../../raw/lectures/code-track-office-hour-guide.md#07-the-setup-four-things)
6. In the IDE's terminal (View, Terminal) run `pip install gradio` (or `pip3 install gradio`); it ends with `Successfully installed gradio`. [Checklist, 2](../../raw/lectures/code-track-tick-list.md#2-stage-1-setup-six-ticks)
7. Run `python app.py` (or `python3 app.py`). The terminal prints `http://127.0.0.1:7860`; open it in your browser. [Checklist, 2](../../raw/lectures/code-track-tick-list.md#2-stage-1-setup-six-ticks)
8. Start an error log: a text file with the error text, what you tried, what fixed it. [Checklist, 2](../../raw/lectures/code-track-tick-list.md#2-stage-1-setup-six-ticks)
9. Replace Hello World with the chat template and run it unchanged: click the example, get Aarav's plan back; type hi, get the follow-up question. [Checklist, 3](../../raw/lectures/code-track-tick-list.md#3-stage-2-the-template)
10. Change three things and nothing else: `GOLDEN_INPUT`, `GOLDEN_OUTPUT`, and the trigger word the if statement looks for. [Office hour guide, 08](../../raw/lectures/code-track-office-hour-guide.md#08-the-template-forty-lines-four-that-matter)
11. Take a screenshot of the browser showing your golden output in the chat. [Checklist, 3](../../raw/lectures/code-track-tick-list.md#3-stage-2-the-template)

## Good to know

- Read the Hello World as the whiteboard: the argument is the input, what follows return is the output, the body is the process. [Notes, 12](../../raw/lectures/code-track-building-ui-notes.md#12-four-lines-that-are-the-whiteboard)
- The template has no intelligence yet; it mocks it with the golden pair. [Office hour guide, 08](../../raw/lectures/code-track-office-hour-guide.md#08-the-template-forty-lines-four-that-matter)
- Learn Gradio from its documentation, not from an LLM. [Notes, 12](../../raw/lectures/code-track-building-ui-notes.md#12-four-lines-that-are-the-whiteboard)
- If def, return and functions are unfamiliar, finish the Big Binary Python prerequisite; lectures will not teach Python syntax. [Notes, 13](../../raw/lectures/code-track-building-ui-notes.md#13-setting-up-and-the-errors-you-should-want-tonight)

See also: [Code track: Building UI pages](../lectures/code-track-building-ui.md), [Fix common errors](fix-common-python-and-gradio-errors.md), [Deploy to Hugging Face Spaces](deploy-a-gradio-app-to-hugging-face-spaces.md)
