---
title: Lecture 4: API as the second interface
summary: Lecture 4 (Sat 03 Oct 2026, both tracks): Round Three, the six parts of a request and reply, CRUD, the Request Builder and practice set.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Lecture 4: API as the second interface

Lecture 4, "API as the second interface", was on Sat 03 Oct 2026, for both tracks. [Sheet, code track](../../raw/sheet/code-track.md#sat-03-oct-2026--4-api-as-the-second-interface) [Sheet, no-code track](../../raw/sheet/no-code-track.md#sat-03-oct-2026--4-api-as-the-second-interface)

It set out to answer: **how does your UI talk to a machine it has never met?** [Notes, 01](../../raw/lectures/lecture-04-notes.md#01-a-face-with-no-brain)

## What happened, in order

- A face with no brain: the UI handed Aarav's workflow straight back; the brain, a model, lives on another machine. [Notes, 01](../../raw/lectures/lecture-04-notes.md#01-a-face-with-no-brain)
- Round Three: the task was to get a diagnosis of Aarav's Friday report through the Zoom chat, and the machine answered every message with a number and at most five words. [Notes, 02](../../raw/lectures/lecture-04-notes.md#02-round-three-the-machine-that-answers-in-codes)
- Each reply forced one part: 429 one sender, 404 address, 400 and 405 action, 401 key, 400 package, until 201 Created. [Notes, 02](../../raw/lectures/lecture-04-notes.md#02-round-three-the-machine-that-answers-in-codes)
- The key pasted in the public chat got "401 Key leaked. Revoked." so the winning message was sent by DM. [Notes, 02](../../raw/lectures/lecture-04-notes.md#02-round-three-the-machine-that-answers-in-codes)
- A READ before any diagnosis existed came back 200 with an empty list: a 200 means your request was fine, not that you got what you wanted. [Notes, 02](../../raw/lectures/lecture-04-notes.md#02-round-three-the-machine-that-answers-in-codes)
- The six parts were named: address is the URL, action the method, key a header, package the body in JSON, code the status code, plus the response body. [Notes, 03](../../raw/lectures/lecture-04-notes.md#03-the-six-parts-named)
- The CRUD quiz: Aarav's actions sorted into Create, Read, Update, Delete and spelled POST, GET, PUT or PATCH, DELETE. [Notes, 04](../../raw/lectures/lecture-04-notes.md#04-the-crud-quiz-create-read-update-delete)
- A Google search is a GET (a Read); asking an LLM is a POST (a Create), because a new reply is made. [Notes, 04](../../raw/lectures/lecture-04-notes.md#google-search-versus-asking-an-llm)

## Numbers to remember

- Request Builder: ten steps, about 90 minutes. [Overview](../../raw/lectures/lecture-04-overview.md#your-path-this-week)
- Practice set: five deliverables, about two hours in total. [Practice set, 02](../../raw/practice/lecture-04-practice-set.md#02-how-it-works)
- Groq free tier: 30 requests a minute and 1,000 a day on `openai/gpt-oss-120b`, per account, not per key. [Practice set, 05](../../raw/practice/lecture-04-practice-set.md#05-rules)
- `llama-3.3-70b-versatile` was retired for free and developer accounts on 16 Aug 2026. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)
- 2xx worked, 4xx you sent something wrong, 5xx their machine failed. [Notes, 05](../../raw/lectures/lecture-04-notes.md#05-what-you-do-this-week)

## Words it introduced

- API: the interface between two machines: a common language plus a protocol. [Notes, 07](../../raw/lectures/lecture-04-notes.md#07-words-you-met)
- Request: address, action, key, package. Response: code and package. [Notes, 07](../../raw/lectures/lecture-04-notes.md#07-words-you-met)
- URL / endpoint: the machine (domain) and the door (path). Method: GET, POST, PUT, PATCH, DELETE. [Notes, 07](../../raw/lectures/lecture-04-notes.md#07-words-you-met)
- CRUD, header, Bearer, body, JSON, status code, HTTPS, REST and backend are defined in the notes' word list. [Notes, 07](../../raw/lectures/lecture-04-notes.md#07-words-you-met)

## After the lecture

- Hand in five things: a 201 from Aarav's service, the break-it table, a Groq 200 twice, where your key belongs, and your own API design. [Practice set, 01](../../raw/practice/lecture-04-practice-set.md#01-what-to-submit-0-of-5-ready)
- Due "before the Lecture 5 practical on Fri 9 Oct", in one thread in the Discord channel. [Practice set, 06](../../raw/practice/lecture-04-practice-set.md#06-where-to-post)
- Office hour: Thu 8 Oct, 8:30 pm IST; milestone steps 1 to 8 done and a draft API table. [Notes, Dates](../../raw/lectures/lecture-04-notes.md#dates)
- Assignment 1 was due Fri 9 Oct, and the practice set does not depend on it. [Notes, Dates](../../raw/lectures/lecture-04-notes.md#dates)

## Pages

- Overview: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/), [raw](../../raw/lectures/lecture-04-overview.md)
- Lecture notes: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/notes), [raw](../../raw/lectures/lecture-04-notes.md)
- Request Builder, the lab: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/request-builder), [raw](../../raw/lectures/lecture-04-request-builder.md)
- Practice set: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/practice-set), [raw](../../raw/practice/lecture-04-practice-set.md)
- Kit, links and commands: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/kit), [raw](../../raw/lectures/lecture-04-kit.md)
- Keys, where a key lives: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/key-safety), [raw](../../raw/lectures/lecture-04-key-safety.md)
- Reading the Network tab: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/network-tab), [raw](../../raw/lectures/lecture-04-network-tab.md)
- Troubleshooting, errors by code: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/troubleshooting), [raw](../../raw/lectures/lecture-04-troubleshooting.md)
- The Wire, optional deep dive: [page](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/the-wire), [raw](../../raw/lectures/lecture-04-the-wire.md)

See also: [CRUD](../concepts/crud.md), [Status code](../concepts/status-code.md), [Request](../concepts/request.md), [JSON](../concepts/json.md), [Backend](../concepts/backend.md), [Keep your Groq key safe](../how-to/keep-your-groq-key-safe.md), [Read the network tab](../how-to/read-the-network-tab.md), [Fix a failed request](../how-to/fix-a-failed-request.md), [Lecture 2](lecture-02.md)
