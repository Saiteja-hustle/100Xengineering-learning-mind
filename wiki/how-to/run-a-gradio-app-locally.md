---
title: Run a Gradio app locally
summary: Install Python and an IDE, put the Gradio Hello World in app.py, pip install gradio, run python app.py. Lecture 3, code track.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Run a Gradio app locally

The Lecture 3 setup that gets the Gradio Hello World, then a chat echo, running on your own machine. [Lecture 3 notes, 13](../../raw/lectures/lecture-03-notes.md#13-setting-up-and-the-errors-you-should-want-tonight)

## Steps

1. Install Python from python.org. [Lecture 3 notes, 13](../../raw/lectures/lecture-03-notes.md#13-setting-up-and-the-errors-you-should-want-tonight)
2. Install one IDE: Google Antigravity, Cursor or VS Code. VS Code is free; Antigravity is free with generous limits; Cursor has a paid plan for its models. [Lecture 3 notes, 13](../../raw/lectures/lecture-03-notes.md#13-setting-up-and-the-errors-you-should-want-tonight)
3. Make a folder, open it in the IDE, create `app.py` and paste the Hello World. [Lecture 3 notes, 13](../../raw/lectures/lecture-03-notes.md#13-setting-up-and-the-errors-you-should-want-tonight)
4. Run `pip install gradio`, then `python app.py`, and open the local link it prints. [Lecture 3 notes, 13](../../raw/lectures/lecture-03-notes.md#13-setting-up-and-the-errors-you-should-want-tonight)
5. For chat, swap `gr.Interface` for `gr.ChatInterface(fn=respond).launch()`, where `respond(message, history)` returns "You typed: " + message. [Lecture 3 notes, 12](../../raw/lectures/lecture-03-notes.md#12-four-lines-that-are-the-whiteboard)

## The Hello World

```
import gradio as gr

def greet(name):
    return "Hello " + name

demo = gr.Interface(fn=greet, inputs="text", outputs="text")
demo.launch()
```

- The argument is the input, the body is the process, what follows `return` is the output. [Lecture 3 notes, 12](../../raw/lectures/lecture-03-notes.md#12-four-lines-that-are-the-whiteboard)

## Good habits

- Predict the error you expect before your first `python app.py`. [Practice set 04](../../raw/practice/lecture-03-practice-set.md#04-rules-of-the-build)
- Log every error: message, cause, fix. Python not found and Gradio not installed count. [Practice set 04](../../raw/practice/lecture-03-practice-set.md#04-rules-of-the-build)
- Learn `gr.Interface` and `gr.ChatInterface` from the Gradio documentation, not from an LLM first. [Practice set 04](../../raw/practice/lecture-03-practice-set.md#04-rules-of-the-build)
- If `def`, `return` and functions are unfamiliar, finish the Big Binary Python prerequisite first. [Lecture 3 notes, 13](../../raw/lectures/lecture-03-notes.md#13-setting-up-and-the-errors-you-should-want-tonight)
- Stuck on installation: post the exact error message and what you already tried in the code track channel. [Practice set 06](../../raw/practice/lecture-03-practice-set.md#06-when-you-are-stuck)

See also: [Lecture 3](../lectures/lecture-03.md), [V0 / MVP](../concepts/v0-mvp.md)
