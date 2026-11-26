---
title: Troubleshooting: Building UI
page: https://100x-curriculum.vercel.app/c8/troubleshooting
file: c8/troubleshooting.html
lecture: 3
about: Troubleshooting · Lecture 3: Building UI · Code track
taken: 2026-11-27
site_commit: 4fd0f0d
words: 322
---

# Troubleshooting: when the app will not run

Python not found, Gradio not installed: you will hit these. Solving them yourself is the start of the debugging muscle.

How to read an error

The machine does not guess. Read the last line of the traceback, find it below, try the fix once. Log the exact error, what you tried and what fixed it.

## 01 The Errors You Should Expect

**python is not recognised / command not found**

Cause

PATH not set during install (Windows), or Mac uses python3.

Fix

Windows: reinstall and tick Add Python to PATH. Mac: use `python3` and `pip3`.

**No module named gradio**

Cause

pip installed into a different Python than the one running.

Fix

python -m pip install gradio

So pip and python match, then run again.

**Address already in use / port 7860**

Cause

The previous app is still running.

Fix

Close the old terminal or press `Ctrl`+`C` in it, then run again.

**IndentationError / SyntaxError**

Cause

A line was pasted with wrong spacing or a missing quote or bracket.

Fix

Re-copy the template exactly; Python counts the spaces at the start of a line.

**Browser shows nothing**

Cause

The URL was retyped wrong, or the terminal was closed.

Fix

Click the link the terminal printed; keep that terminal open while you test.

**def, return and functions are unfamiliar**

Cause

Lectures do not teach Python syntax.

Fix

Finish the [Python bigbinary prerequisite](https://courses.bigbinaryacademy.com/learn-python/) first.

## 02 Still Stuck

| Under 20 minutes in | Read the last line of the traceback, check the list above, try the fix once. |
| --- | --- |
| Same error after 20 minutes | Post in the code track channel on Discord, not general: the exact error, what you tried, a screenshot. |
| You fixed something | Reply in the thread. Your fix is someone else's blocker. |

First-time coders: pair up, and keep the [beginner kit](https://100x-curriculum.vercel.app/c8/beginner-kit) open.
