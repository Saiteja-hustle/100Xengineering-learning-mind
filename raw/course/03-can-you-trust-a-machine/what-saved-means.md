---
title: 3.3 What "saved" means · Can you trust a machine?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/03-can-you-trust-a-machine/what-saved-means
file: c8/module-2/first-principles/03-can-you-trust-a-machine/what-saved-means.html
about: Chapter 3 · trust Lesson 3 of 6 · 3 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 186
---

# What "saved" means

The **server** is the server box on your [Lecture 6](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s07) HLD: the machine, somewhere else, that runs your app and keeps its data. Lecture 4 called it the backend. You type hi and press send.

> Caption: The bubble is on your screen with a small clock beside it. The server loses power right now. Is your message safe?

- Yes. I can see it
- No. Not until the saved mark appears
- Only if my phone has signal

What you just found

| Moment | What is happening | What you see |
| --- | --- | --- |
| Show | Your phone's workbench shows the message. The server has not saved it. | The bubble, with a small clock |
| Save | The server writes the journal line and waits for it to reach the disk. | Nothing new yet |
| Confirm | Only then does the server reply `201 Created`. | The clock turns into the saved mark |

Seeing your message on screen does not mean it is safe. The saved mark does.
