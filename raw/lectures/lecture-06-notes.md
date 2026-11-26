---
title: Lecture Notes: Databases and Domain Modelling
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes
file: c8/module-2/lecture-06-databases-and-domain-modelling/notes.html
lecture: 6
about: Lecture notes · Lecture 6
taken: 2026-11-27
site_commit: 4fd0f0d
words: 2331
---

# It can think. It cannot remember.

Where each piece of an app lives, the storage box we added, and the question it leaves open: what is worth storing?

Sat 10 Oct 2026Instructor: Siddhant GoswamiCohort 8 · Module 2

## 01 The Whiteboard So Far

Three weeks, one diagram. Aarav types his workflow into the UI on **his machine**: the first interface. The UI sends it to **your server**, where the diagnose function lives: the second interface, an API. Your server sends it on to the **LLM on Groq's machine**, which you do not own. The plan comes back the same way.

That is two API calls, and each needs the same four things: **address, action, key, package**. Learn the four, not the tool. The same four connect email (Resend: `POST /emails` with from, to and subject) or data from Instagram and Google Maps (Apify). You never built an LLM. You called a machine that has one.

> Sketch: The whole system so far. The user and the client, then your server. The server talks to two boxes: GroqCloud, which thinks, and a file called storage, which remembers. Brackets underneath: UI in week 1, API in week 2, storage this week.
>
> Caption: The missing box: storage. Your server gets one more box to talk to. GroqCloud thinks. Storage remembers. For now, picture it as a file.

See it drawn, scene by scene: [the lecture on a whiteboard](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/whiteboard).

## 02 Outsource Your Thinking, Not Your Understanding

Anyone can vibe-code this app in a few prompts. The difference shows when it breaks. Groq's docs still list a Llama 3 model that has been retired, so an app built from them gets a 404. Pasting the error back works for a few rounds. Every round you skip understanding adds to a debt, and at some prompt the model can no longer fix what you cannot explain.

The whiteboard is what interviewers, clients and investors ask you to draw: where does each piece live, and why?

## 03 Where Should Each Piece Live?

Why does the LLM sit outside your server? Because of its size. Anyone can download the model files from Hugging Face, but they need more memory than your server or Aarav's laptop has.

| Model | Needs | Where it can live |
| --- | --- | --- |
| GPT-OSS-120B, the model behind Aarav's plans | About 65 GB of memory, plus GPUs | Someone else's machine, reached by API |
| A 7-billion-parameter image model | About 8 to 14 GB of memory | Your own server |
| A 421-million-parameter model | About 2.5 GB | Even the user's machine |

Anything you ship to the user's machine has to fit that machine. This curriculum site has no server at all, because static pages fit everywhere. Size is one deciding factor, and the class added more: network speed (YouTube drops to 360p on a slow connection) and how often something is used (WhatsApp keeps gigabytes of chats on your phone).

**Open thread.** Write down what you use to decide where a piece lives. We close this thread at the end of the deterministic module, when the same decision is tested with 1 user and with 10.

## 04 Aarav's App Forgets

On Monday Aarav pastes his workflow and gets a plan. On Tuesday he reopens the app and types "I implemented the plan, but hit a problem." The call returns a 200 and the model replies, but it has no idea which plan he means. Every request starts from nothing.

## 05 Derive It Before You Name It

The rule in class was to solve this without saying "database". The plainest answers were the best. Keep a `memory.txt`. After every reply, write down who said what, with the date and time. On the next request, send the file along with the prompt, so the model reads yesterday before it answers today.

Real products do the same. Claude's memory, in its settings, is plain text it writes about you. Claude Code remembers a project through one file, CLAUDE.md, with nothing more than read, write and edit. The missing box on the whiteboard is **storage**: anything that keeps things and gives them back. Today that is a file. Later it is a sheet or a database. Start with the file and move up only when it breaks. Paying for a database to solve a file-sized problem is the expensive kind of wrong.

## 06 Where Does Storage Live?

The file is tiny, so why not keep it on Aarav's machine? Browsers allow it. Open ChatGPT, then Inspect → Application → Storage: it keeps about 12 MB on your laptop. Clear it and the data is gone, and you are logged out.

That shows two problems. **The user can wipe it**, and then the app forgets again. **Anyone can read it**, so nothing private can live there. Your API key is the smallest thing you own and the most sensitive. On the client, anyone can copy it and spend money on your account. One classmate's vibe-coded app sent its key to the browser, and a stranger spent the $10 of credit on it.

So the storage, and the key, live on **your server**. The server reaches the file through the file system (read, write, edit), and that is an interface too. Size alone does not decide where a piece lives. Privacy and security decide too.

## 07 The High-Level Design

The whiteboard has a name: the **high-level design** (HLD). It answers three things for every piece of an app: what it is, whose machine it lives on, and how it talks to the others. Here is Aarav's app, the way we drew it in class, with storage on the server.

> Sketch: High-level design of Aarav's app in three zones. Aarav's machine: his laptop (1), Chrome (2) and the UI (3), where he types his workflow in and reads the plan out. Your server (4), with the endpoint POST /diagnose (5) on it, the Groq key, and storage (7): a file, memory.txt, with save and fetch arrows. Groq's machine: a GPU, the endpoint POST /chat/completions (6) and the model gpt-oss-120b, which is 14 files, 65 GB. An API arrow pair joins the UI and your server, and another joins your server and Groq. Underneath: anyone can read and the user can wipe what is on his machine; only you can reach your server; Groq's machine is rented because the model is too big to host.
>
> Caption: Aarav's high-level design: every box, where it lives, and the calls between them. Numbers name the pieces, so you can say "5 calls 6". Dashed zones show whose machine. Arrows are API calls: address, action, key, package.

Read it as one request. Aarav types his workflow into the UI (input). An API call takes it to `POST /diagnose` on your server. The server adds the key and calls the LLM. The plan comes back the same way (output). Storage (7) is new this week: for now, a file.

Now draw one for your own app: [your HLD](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/practice-set#hld) in the practice set.

## 08 What Is Worth Storing?

That is the one question for box 7. Not "what can be stored": everything that passes through your server can. "Worth" makes you weigh it. Store too much and you pay for it, or get sued for it. Store too little and the app forgets.

The answer from class: **the least you need to carry on next time**. To find it, write the questions your app must answer tomorrow, such as "Aarav's last plan" or "every plan this workflow ever got". Whatever those questions need is worth storing. Nothing else is.

## 09 Three Questions Give the Shape

`memory.txt` stored one shape: who, what, when. Aarav's app needs more: his conversations, his workflows, and every plan each workflow got. The lab splits "what is worth storing?" into three questions:

1. What are the things? Can the app create, read, update and delete one on its own, and can there be many? A conversation passes. "9:12 am" fails: it only says when one message was sent, so it is a fact. Each thing gets a **table**. In the lab it is a block on Aarav's board first, and becomes a table in Level 6.
2. What does each thing have? The facts you need to recreate one. For a message: who said it, what, and when. Each fact is a **column**. Tone is a fact on a plan today. If users could save named tones, it would become a thing. What the product does with it decides.
3. How do they connect? Ask two questions, both ways. Can one conversation have many messages? Yes. Can one message sit in many conversations? No. The two answers give the link its **shape**: one-to-many (most links), many-to-many (both yes: a third table), or one-to-one (both no, and rare: often the two are one table).

This is **domain modelling**: the smallest description of your user's world that still answers the product's questions.

Practise it: [Level 1](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab#s1) for things, [Level 2](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab#s2) for facts, [Level 3](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab#s3) for links.

## 10 Keys and Pointers

Every row needs an address that never repeats. Its words cannot be it: two messages can both say "okay". So number the rows. The number goes in a column called `id`, and that column is the row's **key**. A link is a column on the **many side** that holds the other row's id. Why the many side? A cell holds one value. Conversation 7 has many messages, but each message is in one conversation. `conversation_id = 7` on a message means "I belong to conversation 7". That column is a **pointer** (the formal word is foreign key).

When both sides are many, no single cell can hold "many". A workflow uses many tools, and Jira appears in many workflows. A third table, `workflow_tools`, holds one row per pairing, and facts about the pairing, such as how often, live on that row.

Practise it: [Level 3](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab#s3), pair by pair.

## 11 Two Rules That Save You Later

**History is a row, not a cell.** A plan saved in a cell gets erased by the next plan. Give each diagnosis its own row with a time on it, the same timestamp idea as `memory.txt`.

**Rows for facts, files for bytes.** A screenshot cannot go in a cell. It goes in file storage, and a row keeps its link, its name, and the message it came with.

Practise it: [Level 4](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab#s4) for rows or files, and the hospital brief in [the Arena](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab#s6) for history.

## 12 Aarav's Model

Eight tables, each one placed by hand in the lab. This is what goes in storage (7):

| Table | Columns | Points to |
| --- | --- | --- |
| users | id, name |   |
| conversations | id, user_id, started_at | users |
| messages | id, conversation_id, role, content, created_at | conversations |
| attachments | id, message_id, file_url, file_name | messages |
| workflows | id, user_id, description | users |
| diagnoses | id, workflow_id, plan, tone, created_at | workflows |
| tools | id, name |   |
| workflow_tools | id, workflow_id, tool_id, how_often | workflows, tools |

Every noun in your Lecture 4 API addresses is a thing here. `POST /workflows` creates a row in workflows. The API is how a request reaches a row. The model is done when it answers your questions. Three for Aarav:

- **His last conversation, every message in order:** follow user_id, then conversation_id, then sort by created_at.
- **Every plan this workflow ever got, oldest first:** diagnoses by workflow_id. History exists because a plan is a row.
- **Which screenshot went with which message:** attachments by message_id. The bytes sit behind file_url.

Practise it: [Level 5](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab#s5), the boss level: answer these three on the board you built.

## 13 Next: The Storage Box Gets Real

Lecture 7, Fri 16 Oct. These tables go into Supabase, and a row survives a refresh.

**Words from this lecture**

- **Client side**: The user's machine. The user can wipe anything stored there, and anyone can read it.
- **Server side**: A machine you control. Keys and stored data live here.
- **Storage**: Anything that keeps things and gives them back: a file, a sheet, a database.
- **Timestamp**: The date and time saved with each entry, so you know when it was said.
- **High-level design**: The whiteboard: every box, where it lives, and the calls between them.
- **Domain model**: The smallest description of your user's world that still answers the product's questions.
- **Block**: A thing drawn on the board in the lab. It becomes a table.
- **Thing (entity)**: Created, read, updated and deleted on its own, and there can be many. Gets a table.
- **Fact (attribute)**: What you need to recreate one of the thing. Gets a column.
- **Key (primary key)**: The row's address, usually id. Never repeats.
- **Pointer (foreign key)**: A column on the many side holding another row's id.
- **Shape**: One-to-many, many-to-many or one-to-one. Found by asking "one A, many B?" and "one B, many A?".
- **Many side**: The side with only one to point at. It holds the pointer.
- **Third table (join table)**: One row per pairing when both sides are many.
- **File storage**: Where bytes live. The row keeps the link.

Decide what is worth storing before you pick where to store it.Draw your HLD, do the [lab](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab), then [submit the practice set](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/practice-set) before Thu 15 Oct, 8:30 pm IST.

Keep this

Storage is just a way to remember. Keep it on your server, where the user cannot wipe it and nobody else can read it. Store only what your app needs to answer its questions next time. The [Modelling Lab](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab) turns "what is worth storing?" into three questions, and then into seven levels you play.
