---
title: Deploy a Gradio app to Hugging Face Spaces
summary: Put a tested app.py on a shareable link: free ZeroGPU, two Spaces, account must be 30 days old. Code track, Building UI office hour.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Deploy a Gradio app to Hugging Face Spaces

Hugging Face Spaces is the lowest-cost, fastest route to a link for a Gradio app; online it is the same file, with a link other people can open. [Office hour guide, 10](../../raw/lectures/code-track-office-hour-guide.md#10-putting-it-on-a-link-hugging-face-spaces)

## Before you start

- Build and test locally first. [Office hour guide, 10](../../raw/lectures/code-track-office-hour-guide.md#10-putting-it-on-a-link-hugging-face-spaces)
- Free hardware is ZeroGPU only, you get two free Spaces, and a new account must be 30 days old before it can use them. [Office hour guide, 10](../../raw/lectures/code-track-office-hour-guide.md#10-putting-it-on-a-link-hugging-face-spaces)
- So create your Hugging Face account at huggingface.co/join now, even if you deploy nothing. [Checklist, 4](../../raw/lectures/code-track-tick-list.md#4-stage-3-the-link-optional-this-week)
- No one is asked to pay for a Space. [Office hour guide, 10](../../raw/lectures/code-track-office-hour-guide.md#10-putting-it-on-a-link-hugging-face-spaces)

## Steps

1. Log in at huggingface.co, click the plus button, New Space (or go to huggingface.co/new-space). [Office hour guide, 10](../../raw/lectures/code-track-office-hour-guide.md#10-putting-it-on-a-link-hugging-face-spaces)
2. Name it (for example `c8-ui`), choose the Gradio SDK, and start blank, not from a template. [Office hour guide, 10](../../raw/lectures/code-track-office-hour-guide.md#10-putting-it-on-a-link-hugging-face-spaces)
3. Hardware: the free ZeroGPU option. Visibility: public to share the link, private otherwise. [Office hour guide, 10](../../raw/lectures/code-track-office-hour-guide.md#10-putting-it-on-a-link-hugging-face-spaces)
4. Click Create, choose Create the app.py file, paste your tested app.py, and click Commit new file. [Office hour guide, 10](../../raw/lectures/code-track-office-hour-guide.md#10-putting-it-on-a-link-hugging-face-spaces)
5. Wait for the build. From the three-dot menu choose Embed this Space to get the shareable link. [Office hour guide, 10](../../raw/lectures/code-track-office-hour-guide.md#10-putting-it-on-a-link-hugging-face-spaces)
6. Open the link on your phone; if it opens on a different device, it is live. [Checklist, 4](../../raw/lectures/code-track-tick-list.md#4-stage-3-the-link-optional-this-week)
7. To change anything, edit app.py in the Space and commit again. [Office hour guide, 10](../../raw/lectures/code-track-office-hour-guide.md#10-putting-it-on-a-link-hugging-face-spaces)

## Good to know

- The link stage was optional in the Building UI week. [Checklist, 4](../../raw/lectures/code-track-tick-list.md#4-stage-3-the-link-optional-this-week)
- Gradio is a learning medium, not a production tool. [Office hour guide](../../raw/lectures/code-track-office-hour-guide.md#vocabulary-installed-tonight)

See also: [Set up Python and Gradio](set-up-python-and-gradio-first-time.md), [Code track: Building UI pages](../lectures/code-track-building-ui.md)
