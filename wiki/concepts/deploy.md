---
title: Deploy
summary: Deploy, from Lecture 7: put your code on a rented machine with a URL; vercel --prod is the production one. Laptop vs own server vs Vercel.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Deploy

To deploy is to "Put your code on a rented machine with a URL." `vercel --prod` is the production one. [Lecture 7 notes, 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)

## How Lecture 7 derived it

- Your laptop is a personal computer: shut it and the app is gone, and one person's RAM and bandwidth cannot serve ten thousand users. [Lecture 7 notes, 03](../../raw/lectures/lecture-07-notes.md#03-rent-the-machine)
- Your own server is an independent house: you own the locks, the power backup and every attack vector. Maintenance is the real cost. [Lecture 7 notes, 03](../../raw/lectures/lecture-07-notes.md#03-rent-the-machine)
- Vercel is the Airbnb: furnished, walk in, pay for what you use. The hobby plan is free. [Lecture 7 notes, 03](../../raw/lectures/lecture-07-notes.md#03-rent-the-machine)
- Vercel abstracts where your machine is and how you control it. You still decide what it stores and how it serves an API. [Lecture 7 notes, 03](../../raw/lectures/lecture-07-notes.md#03-rent-the-machine)

## What to deploy first

- The one function, not the UI. The UI can call it from anywhere once the function has an address. [Lecture 7 notes, 06](../../raw/lectures/lecture-07-notes.md#06-step-02--strip-it-to-the-function)

## Common mistakes

- Running the command from the wrong directory stalled the live demo. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
- `vercel dev` is only a local preview. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
- A file such as `memory.txt` works locally and fails on Vercel. [Lecture 7 notes, 11](../../raw/lectures/lecture-07-notes.md#11-next-lecture-8-saturday-6-pm)
- Never hardcode the key to make the 500 go away. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)

See also: [Lecture 7](../lectures/lecture-07.md), [Deploy a FastAPI app to Vercel](../how-to/deploy-a-fastapi-app-to-vercel.md)
