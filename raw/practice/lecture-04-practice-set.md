---
title: Practice Set: API as the Second Interface
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/practice-set
file: c8/module-2/lecture-04-the-second-interface/post-lecture/practice-set.html
lecture: 4
about: Practice set · Follows Lecture 4 · Both tracks
taken: 2026-11-27
site_commit: 4fd0f0d
words: 1145
---

# Practice Set: API as the Second Interface

Send real requests to real machines, put a model behind one of them, then design every request your own app needs.

Due before the Lecture 5 practical, Fri 9 Oct.Office hour Thu 8 Oct, 8:30 pm IST.

The brief

Work through the ten steps of the Request Builder in your browser, keep what each step produces, and finish by writing the API table for your own app.

## 01 What to Submit 0 of 5 ready

Tick each deliverable when it is ready. Ticks save on this device.

- 1. A 201 from the real Aarav serviceA screenshot of the reply with the diagnosis in it. Mask your key if it shows anywhere. Earned in [step 4](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/request-builder#s4).
- 2. The "break it" tableFor 400, 401, 404 and 405, plus the 500 from `/aarav/broken`: what you changed, the code you got, and the part it points to. Use the template below. Earned in [step 5](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/request-builder#s5).
- 3. A 200 from Groq, twiceThe two answers to the same request, side by side, and one line: which would you trust, and why? Earned in [step 8](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/request-builder#s8).
- 4. Where your key was, and where it should beOne sentence: where you found your key in DevTools, and which box it should live in instead. Never a screenshot of a key. Earned in [step 9](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/request-builder#s9).
- 5. Design your APIEvery request your app needs, in the table format in Design your API. At least one request calls a model. Every key marked with the box it lives in. Earned in [step 10](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/request-builder#s10).

### Template for deliverable 2: break it on purpose

| What I changed | Code I got | The part it points to |
| --- | --- | --- |
| Example: deleted the closing brace of the package | 400 | package |
|   | 401 |   |
|   | 404 |   |
|   | 405 |   |
| Sent anything to `/aarav/broken` | 500 | None of yours: their machine |

## 02 How It Works

1. **Open the Request Builder.** Everything happens in that page. Nothing to install.
2. **Do the steps in order, 1 to 10.** Each step ends with a checkpoint. Tick it when you have the result; ticks save on this device.
3. **Keep what the steps produce.** Screenshots and short notes, as listed in What to submit.
4. **Post it** in the Discord channel before the Lecture 5 practical. Before that, the [office hour on Thu 8 Oct at 8:30 pm IST](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/troubleshooting#s04) checks your progress: steps 1 to 8 done and a draft of your API table.

Plan for about two hours in total. Step 8 needs a free Groq account; create it with Google, no card needed.

[Open the Request Builder](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/request-builder)

## 03 Code Track and No-Code Track

**Both tracks: every step, in the browser.** The Request Builder sends real requests for you. You fill in the four parts and read the reply. That is the whole skill, whichever track you are on.

**Code track, optional extra: run step 8 in Python.** If you set up Python in Lecture 3, run the Python version of the Groq request shown in step 8. It becomes the body of your FastAPI route in Lecture 5.

**No-code track: the same four boxes in any HTTP step.** Every no-code tool that calls an API asks for the same things: URL for the address, Method for the action, a header named Authorization for the key, and a JSON body for the package. Each step in the Request Builder shows the mapping. In Lecture 5, Antigravity will ask you for the same parts.

## 04 Deliverable 5: Design Your API

Use your Assignment 1 observation. If your hypothesis is not ready yet, use Aarav's workflow. Start from one question: what does your user do, and which of those actions would your app need another machine for?

### The worked example: Aarav's app

| CRUD | Method | Address | Package in | Reply | Key |
| --- | --- | --- | --- | --- | --- |
| Create | POST | /workflows | {"description": "..."} | 201 + workflow id · 400 if the description is missing | None from the UI |
| Read | GET | /workflows/{id} | none | 200 + the workflow · 404 if no such id | None from the UI |
| Create | POST | /workflows/{id}/diagnoses | none; the backend sends the workflow to Groq | 201 + diagnosis · 5xx if Groq fails | Groq key, in the backend |
| Read | GET | /workflows/{id}/diagnoses | none | 200 + past diagnoses | None from the UI |

Three boxes sit behind that table: **UI → backend → Groq**. The UI calls only the backend. The backend holds the Groq key and stores the data, because a page can do neither.

### Your table

| CRUD | Method | Address | Package in | Reply, with codes | Key, and the box it lives in |
| --- | --- | --- | --- | --- | --- |
|   |   |   |   |   |   |
|   |   |   |   |   |   |
|   |   |   |   |   |   |
|   |   |   |   |   |   |

### Check your table before you post

- Every action is one of Create, Read, Update, Delete, spelled with the matching method.
- Addresses are nouns (`/workflows`), not verbs (`/getWorkflow`).
- At least one request calls a model.
- No key sits in the UI box.
- Each reply lists the success code and at least one failure code.

## 05 Rules

- **Predict the code before you send.** Write down the code you expect before every request in steps 4 to 6. Keep the prediction even when it is wrong; the wrong ones are where you learn.
- **Never paste a key in Discord.** Not in a message, not in a screenshot, not in an AI chat. If a key leaks, revoke it and create a new one. See [step 9](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/request-builder#s9).
- **Use your own Groq account.** Groq's free limits apply per account, not per key: 30 requests a minute and 1,000 a day on `openai/gpt-oss-120b`. A shared account runs out for everyone at once.
- **Stuck for more than 20 minutes?** Check [Troubleshooting](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/troubleshooting) first. Then post in the Discord channel: the exact error and code, what you tried, and the request with the key masked.

## 06 Where to Post

Post all five deliverables in one thread in the Discord channel, before the Lecture 5 practical on Fri 9 Oct. The [office hour on Thu 8 Oct](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/troubleshooting#s04) goes through the Groq step and reviews API designs from that thread. Bring a draft; it does not need to be finished.

Four things in, two things out.
