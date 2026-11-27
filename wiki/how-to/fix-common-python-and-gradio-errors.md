---
title: Fix common Python and Gradio errors
summary: Cause and fix for python not found, No module named gradio, port 7860 in use, IndentationError, blank browser; when and how to post for help.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Fix common Python and Gradio errors

The errors first-time coders hit when running a Gradio app, with the cause and fix the course gives. [Troubleshooting](../../raw/lectures/code-track-troubleshooting.md#troubleshooting-when-the-app-will-not-run)

## Steps

1. Read the last line of the traceback; it names the error. [Troubleshooting](../../raw/lectures/code-track-troubleshooting.md#troubleshooting-when-the-app-will-not-run)
2. Find it in the list below and try the fix once. [Troubleshooting](../../raw/lectures/code-track-troubleshooting.md#troubleshooting-when-the-app-will-not-run)
3. Log the exact error, what you tried and what fixed it. [Troubleshooting](../../raw/lectures/code-track-troubleshooting.md#troubleshooting-when-the-app-will-not-run)
4. Same error after 20 minutes: post in the code track channel on Discord, not general. [Troubleshooting, 02](../../raw/lectures/code-track-troubleshooting.md#02-still-stuck)
5. A good help post has three parts in this order: the error (exact text), what I tried, a screenshot. [Checklist, 6](../../raw/lectures/code-track-tick-list.md#a-good-help-post-has-exactly-three-parts-in-this-order)
6. When you fix something, reply in the thread; your fix is someone else's blocker. [Troubleshooting, 02](../../raw/lectures/code-track-troubleshooting.md#02-still-stuck)

## The errors

- `python is not recognised / command not found`: PATH not set during install (Windows), or Mac uses python3. Fix: Windows, reinstall and tick Add Python to PATH; Mac, use `python3` and `pip3`. [Troubleshooting, 01](../../raw/lectures/code-track-troubleshooting.md#01-the-errors-you-should-expect)
- `No module named gradio`: pip installed into a different Python than the one running. Fix: `python -m pip install gradio`, then run again. [Troubleshooting, 01](../../raw/lectures/code-track-troubleshooting.md#01-the-errors-you-should-expect)
- `Address already in use / port 7860`: the previous app is still running. Fix: close the old terminal or press Ctrl+C in it, then run again. [Troubleshooting, 01](../../raw/lectures/code-track-troubleshooting.md#01-the-errors-you-should-expect)
- `IndentationError / SyntaxError`: a line was pasted with wrong spacing or a missing quote or bracket. Fix: re-copy the template exactly; Python counts the spaces at the start of a line. [Troubleshooting, 01](../../raw/lectures/code-track-troubleshooting.md#01-the-errors-you-should-expect)
- Browser shows nothing: the URL was retyped wrong, or the terminal was closed. Fix: click the link the terminal printed and keep that terminal open. [Troubleshooting, 01](../../raw/lectures/code-track-troubleshooting.md#01-the-errors-you-should-expect)
- def, return and functions are unfamiliar: lectures do not teach Python syntax. Fix: finish the Big Binary Python prerequisite first. [Troubleshooting, 01](../../raw/lectures/code-track-troubleshooting.md#01-the-errors-you-should-expect)

## Good to know

- These errors are expected; solving them yourself is the start of the debugging muscle. [Troubleshooting](../../raw/lectures/code-track-troubleshooting.md#troubleshooting-when-the-app-will-not-run)
- First-time coders: pair up with another first-time coder and swap screens. [Checklist, 6](../../raw/lectures/code-track-tick-list.md#6-where-to-post-and-how)
- The office hour reviews the error log, not just the screenshot of success. [Office hour guide, 09](../../raw/lectures/code-track-office-hour-guide.md#09-the-errors-you-should-expect)

See also: [Set up Python and Gradio](set-up-python-and-gradio-first-time.md), [Code track: Building UI pages](../lectures/code-track-building-ui.md)
