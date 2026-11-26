---
title: Lecture 6 on a Whiteboard
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/whiteboard
file: c8/module-2/lecture-06-databases-and-domain-modelling/whiteboard.html
lecture: 6
about: Cohort 8 · Module 2 · Lecture 6
taken: 2026-11-27
site_commit: 4fd0f0d
words: 2261
---

# Lecture 6, on a whiteboard

Your app can think. Today it learns to remember.

P to present · ← → to move · Esc to leave

Part 1 · The story so far

01 · Week 1

## The first interface: UI

> Sketch: A person types into a laptop and sees the reply. The laptop shows a browser with a small chat app. This is the client, your machine. Input, process and output all happen in this one box.

A human cannot talk to a machine directly. The interface is where the two meet. You built one: an app that runs in your browser, on your machine. That machine is the **client**.

02 · The limit

## Some work does not fit in that box

> Sketch: Left, a laptop with 16 GB of memory. Middle, a screenshot of OpenAI's gpt-oss-120b on Hugging Face: 117 billion parameters in 15 files, 65 GB. An arrow to the laptop is crossed out: 65 GB does not fit in 16 GB. An arrow to one H100 GPU with 80 GB: it fits.

The real file: OpenAI's **gpt-oss-120b** on Hugging Face. 117 billion parameters in 15 files, 65 GB in all. It needs one 80 GB GPU, like an NVIDIA H100. Your laptop has 16 GB.

Size decides, not the word "LLM". Its little sibling, gpt-oss-20b, does run in 16 GB. The 120b does not.

03 · Week 2

## The second interface: API

> Sketch: The client, your laptop, sends a request to the server, another machine. The request carries four parts: address, action, key and package. The reply comes back with a code and a package.

A phone call between machines. The client asks, the server answers. The server only does what the request says, so the request has to say it exactly: address, action, key, package. The reply is a code and a package.

04 · Lecture 5

## What you built: a server that calls another server

> Sketch: Left to right: you, your app on a laptop (the client), your server, and GroqCloud's server, where the gpt-oss-120b files from Hugging Face run. Your server answers your app and calls GroqCloud, both over an API.

Your app is the client and your server answers it. Then your server turns client and calls GroqCloud, where the same gpt-oss-120b files from Hugging Face are loaded and answering. Client and server are roles, not machines.

05 · The gap

## It can think. It cannot remember.

> Sketch: Monday: Aarav sends his weekly workflow and gets a plan. He closes the tab and the server restarts. Tuesday: Aarav writes, Hey, I implemented the plan, and this is the problem. The app replies, Which plan?

Monday, Aarav pastes his week and gets a plan. Tuesday, he comes back to follow up, and the app asks which plan. Nothing was ever written down.

06 · Week 3 · this week

## The missing box: storage

> Sketch: The whole system so far. You, the client, your server. The server talks to two boxes: GroqCloud, which thinks, and a file called storage, which remembers. Brackets underneath: UI in week 1, API in week 2, storage this week.

Your server gets one more box to talk to. GroqCloud thinks. Storage remembers. For now, picture it as a file that lives outside the app.

Part 2 · Memory and storage

07 · Why it forgot

## Memory dies. Storage survives.

> Sketch: Left, while the app runs: messages sit in memory inside the server, and a storage file sits outside it. Right, after a restart: memory is wiped, the storage file is still there.

Everything a running app holds lives in memory, and memory dies when the app stops. Storage sits outside the app, on disk, and keeps things after the app is gone. Nothing about the model changes. Only where the words live.

08 · What goes in the file?

## Storage needs a shape

> Sketch: Left, a file called chat.txt with every message run together, and questions: who said it, when, which chat? Right, the same messages as a table: columns who, what, when, one row per message.

To bring a message back, storage has to know who said it, what was said, and when. One row per message, one column per fact. That shape is a **table**. And you cannot store a shape you have never described.

Part 3 · Describe the shape

09 · Domain modelling

## Three questions: things, facts, links

> Sketch: Three sticky notes. Things: what are the things? They become tables. Facts: what does each thing have? They become columns. Links: how do they connect? They become pointers.

The domain is your user's world. The model is the smallest description of it that still answers the product's questions. Paper first, no tool yet.

10 · Take Aarav's chat apart

## Every word is a thing or a fact

> Sketch: Left, Aarav's chat: Monday's conversation with his weekly workflow (Jira, the dashboard, Slack), sent at 9:12 am, the app's plan, and Tuesday's conversation asking for a more casual tone. Right, a table pulling the parts out. Things: user, conversation, message, workflow, plan, tool. Facts: name, text, who sent it, time sent, tone. Links: one user to many chats, one chat to many messages, one workflow to many plans, workflows to tools.

Pull every noun out of the chat and sort it. Most are things: each gets its own table. The rest only describe a thing: those are facts, and each becomes a column.

11 · Question 1

## Is it a thing? The Create, Read, Update, Delete test

> Sketch: A checklist. Message, conversation and Jira pass: the app can create, read, update and delete each on its own, and there can be many. They are things. 9:12 am and casual fail: each only describes one message or one plan, so they are facts.

Nouns are clues, not answers. A thing is something the app can create, read, update and delete on its own, and there can be many. A word that fails only describes a thing: it is a fact, a column on that thing's table. The most common beginner move is splitting into too many tables. This test is how you refuse.

12 · Question 2

## What does each thing have?

> Sketch: Left, a message card: who, Aarav; what, here's my workflow; when, Monday 9:12 am. Facts are what you need to recreate one. Right, a plan with tone casual. Today tone is a fact. If users could save and reuse named tones, tones become a thing of their own.

A fact is what you need to recreate one of the thing. Take the message away and "content" means nothing; that is how you know it is a fact. The word does not decide where it goes. What the product needs to do with it decides.

13 · Question 3

## How do they connect? Three shapes

> Sketch: Three shapes of a link. One-to-one: rare, maybe one table. One-to-many: one chat, many messages, a pointer on the many side. Many-to-many: workflows and tools cross, so a third table holds the pairs.

Every link you can say out loud has one of three shapes. One-to-many is most of every model you will ever draw. The rule to carry: **the many side points back**.

14 · Keys and pointers

## Every row needs an address

> Sketch: Two tables. Conversations: ids 7 and 8. Messages: ids 101 to 104, each with a conversation_id. Two messages both say okay; their ids tell them apart. Arrows from conversation_id back to the conversation rows: the many side points back.

Two messages both say "okay". The app tells them apart by a **key**: an id that never repeats, like an apartment number. A link is then just a column on the many side that holds the other row's key. `conversation_id = 7` means "I belong to conversation 7".

15 · Many-to-many

## When both sides are many, add a third table

> Sketch: Workflows on the left, tools on the right, and workflow_tools in the middle: one row per pairing, with how_often on each row. How often Aarav uses Jira belongs to the pairing.

No single cell can hold "many". So a third table holds one row per pairing. How often Aarav uses Jira belongs to neither Jira nor the workflow. It belongs to the pairing, so it lives on that row. Ask what each value describes, and put it there.

16 · History

## History is a row, not a cell

> Sketch: Left, the plan kept in a single cell: the casual plan overwrote Monday's formal plan, which is gone. Right, a diagnoses table with two rows for workflow 1, the formal plan on Monday and the casual plan on Tuesday. Both survive; the newest is current.

Aarav asks for the plan again, in a casual tone. A cell holds one value, so the new plan erases the old one. If the product must remember what was true before, make it a row with a time on it.

17 · Rows or files

## Rows for facts, files for bytes

> Sketch: A screenshot, jira-board.png, is bytes, so it goes into file storage. An attachments row keeps the link to it, which message it came with, and its name.

A cell holds a value you can type: text, a number, a date, yes or no. A screenshot is bytes. It goes in file storage, and a row keeps the link plus the facts about it: which message it came with, its name, when it arrived.

Part 4 · Put it together

18 · The final tables

## Aarav's chat, as rows

> Sketch: Three tables filled from Aarav's chat. Users: 1, Aarav. Conversations: 7 on Monday and 8 on Tuesday, both for user 1. Messages 101 to 105 each point to a conversation. Message 105, I implemented the plan, points back to conversation 7.

Monday and Tuesday, written down. Every message knows its conversation, and every conversation knows its user. Tuesday's follow-up, row 105, points back to Monday's conversation 7, where the plan lives.

19 · How it all works

## Tuesday again, with storage

> Sketch: Six steps. 1, the client sends Aarav's follow-up. 2, the server saves it as row 105. 3, the server fetches conversation 7 from storage. 4, it sends the history and the new question to GroqCloud. 5, GroqCloud answers. 6, the client shows: In Monday's plan, step 3, let's fix the export.

The same follow-up: "Hey, I implemented the plan, and this is the problem." Now the server saves it, fetches conversation 7 from storage, and sends the history with the new question to GroqCloud. The model still remembers nothing. Your system does.

20 · Aarav's whole model

## Storage with a shape has a name

> Sketch: Eight tables and their pointers: users; conversations and workflows point to users; messages point to conversations; attachments point to messages; diagnoses point to workflows; workflow_tools point to workflows and tools. Together: a database.

Eight tables, and the pointers between them, kept outside the app. That is a **database**. Every arrow is a many side pointing back.

21 · Back to Lecture 4

## The API is how a request reaches a row

> Sketch: POST /workflows reaches the server and creates one row in workflows. POST /workflows/1/diagnoses creates one row in diagnoses with workflow_id 1. Every noun in an address is a thing in the model.

Your API table from the Lecture 4 practice set and these tables are one picture. The address names the thing. The action says what to do to its row.

22 · Check your model

## Done means it answers the questions

> Sketch: Three product questions and the pointer path that answers each. Aarav's last conversation, every message in order: users to conversations to messages. Every plan this workflow ever got: workflows to diagnoses, oldest first. Which screenshot went with which message: messages to attachments. Then try to break it: a message with no conversation is refused.

A model is not done when it looks tidy. It is done when it answers what the product must ask. Write your own three questions first, trace each answer along the pointers, then try to create a wrong state and make sure the model refuses it.

23 · Your turn

## Five more briefs, one move each, then your own app

> Sketch: Six cards. The pet clinic: one-to-many. The music library: thing or fact. The corner bakery: many-to-many. University grades: the fact of a pairing. Hospital assignments: history is a row. Your own app: the three questions.

The Modelling Lab, in seven levels. Levels 1 to 5 rebuild Aarav's model by hand, the Arena drills one move per brief, and Level 7 is your own app. Practice set due before Thu 15 Oct, 8:30 pm IST.

24 · The full picture

## Three weeks, three boxes

> Sketch: The whole system. You, the client, your server, GroqCloud which thinks, and the database which remembers. UI in week 1, API in week 2, the database in week 3. Next week the tables go into Supabase.

UI for humans. API for machines. A database for memory. [Lecture 8, Sat 17 Oct](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/whiteboard): these exact tables, typed into Supabase, and a row that survives a refresh. Nothing new to model. That is why we did it on paper first.

You cannot store what you cannot describe.Read the [notes](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes), then do the [Modelling Lab](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab).
