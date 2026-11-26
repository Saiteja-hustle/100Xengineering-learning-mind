---
title: Lecture 8 on a Whiteboard
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/whiteboard
file: c8/module-2/lecture-08-end-to-end-mvp/whiteboard.html
lecture: 8
about: Cohort 8 · Module 2 · Lecture 8
taken: 2026-11-27
site_commit: 4fd0f0d
words: 3268
---

# Lecture 8, on a whiteboard

A database is a machine at an address. SQL is its package.

Sat 17 Oct 2026, 6 pm IST. Before this: [Lecture 7 notes](https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/notes). After: [Lecture 8 notes](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/notes)

The code: [github.com/Siddhant-Goswami/c8-db](https://github.com/Siddhant-Goswami/c8-db), steps 01 to 08

P to present · ← → to move · Esc to leave

Part 1 · Local first

01 · Lectures 6 and 7

## Three boxes, and storage was a file on your server

> Sketch: The system from Lecture 6. You and the client, your server with a file called memory.txt beside it inside the same dashed zone, and GroqCloud, which thinks. Brackets underneath: UI in week 1, API in week 2. A note: today this file dies, and storage becomes a machine.

On Friday the key left the browser: one function behind a route on Vercel, Gradio as a client. Last week's high-level design: UI for humans, API for machines, and storage for memory. We drew storage as a file on your server, and on paper we gave it a shape: eight tables, every arrow a many side pointing back. Today: run it locally first, decide what is worth storing, build that file, see where it breaks, and move it to a machine built for the job.

02 · [Steps 03 and 04](https://github.com/Siddhant-Goswami/c8-db/tree/main/04-gradio-client)

## Local first, then production: only the address changes

> Sketch: Inside a dashed box labelled your laptop, local: Gradio on the laptop posts to slash api slash diagnose on a server run by uvicorn at 127.0.0.1 port 8000. A second arrow leaves the box to your app on Vercel. Swap the address, nothing else. 127.0.0.1 means this machine: never share it.

Keep two environments apart. Local is everything on your laptop: `uvicorn api.index:app --reload` serves the API at `127.0.0.1:8000`, and the step 04 Gradio file posts to it with the same action, address and package as the Groq call in Lecture 5, minus the key. When it works, swap that one address for your `vercel.app` URL, stop the local server, and it still answers. A localhost link opens on your machine and nobody else's, so anything you share has to be deployed.

03 · Production

## Read the logs on someone else's machine

> Sketch: A log row from Vercel's Logs tab: 18:29, POST slash api slash diagnose, 200, 2.77 seconds. Below, the trip it records: your laptop in Mumbai, to the Vercel function in Washington DC, to GroqCloud as an external call. No terminal on someone else's machine: the Logs tab is your terminal.

On your laptop every request prints in the terminal. Vercel's machine has no terminal you can open, so open the project's Logs tab instead. One row tells the whole trip: received in Mumbai, routed to Washington DC, one external call to Groq, 2.77 seconds, status 200. When something is a 404 or a 500 in production, this is where you look first.

Part 2 · What is worth storing

04 · What is worth storing

## Store the least that tests the bet

> Sketch: A sticky note with the hypothesis: given a workflow diagnosis, 6 of 10 early-career people map one repeated workflow and build an app. An arrow down to three boxes kept: users, workflows, diagnoses. Three boxes struck out for later: messages, conversations, tools. The fewest things that can prove or kill the bet.

The Modelling Lab gave you the full picture: users, workflows, messages, conversations, diagnoses, tools. Do not build all of it. Ask what is the cheapest data that can test the hypothesis. Here that is a user, the workflow they write, and the diagnosis you give back. Without those three the experiment cannot run. Everything else can wait until users ask for it.

05 · Facts, ids and links

## An ER diagram: one user, many workflows, one plan each

> Sketch: Three boxes. Users: id, name, created_at. Workflows: id, user_id, description, created_at. Diagnoses: id, workflow_id, plan, created_at. A violet arrow from user_id back to users, marked one to many. A violet arrow from workflow_id back to workflows, marked one to one for now. An id tells two Miras apart, and a link is an id stored on the other side.

Facts: a user has a name, a workflow has a description, a diagnosis has a plan, and each gets a time. Each also gets an id, because two people can both be called Mira. One user writes many workflows, and each workflow has one owner, so `user_id` sits on the workflow. Under today's rules each workflow gets one plan, so workflow to diagnosis is one to one. Whether it should allow more is not a guess. Run both versions with ten users and keep the cheaper one unless they need the other.

Part 3 · The file, and where it breaks

06 · [Step 05](https://github.com/Siddhant-Goswami/c8-db/tree/main/05-memory-txt)

## The Lecture 6 storage box, built: memory.txt

> Sketch: Six numbered steps. 1, httpie posts a workflow to your local server. 2, the server reads memory.txt. 3, it asks GroqCloud. 4, the plan comes back. 5, the server writes the file back with one more line. 6, the plan returns to the laptop. GET slash api slash plans returns every line. Locally it works.

This is the file we drew last week. Write the steps in English before reading the code: read the file, run the same `diagnose`, build one line with the time, the workflow and the plan, and write it all back, because `"w"` replaces everything. The timestamp is the step most people miss. Users are left out on purpose: for one user, Aarav, two facts are enough.

A second route reads the whole file. Run it locally, send a workflow from Gradio, open `memory.txt`: the time, the input and the plan are there. Persistence was four lines.

07 · Two writers

## 100 users, 60,000 lines, and two writers at once

> Sketch: Jagan and Vineet both POST to the local server on a count of three. The sequence: Jagan reads the empty file, Vineet reads the empty file, Jagan writes his plan, Vineet writes her plan. The file now holds only Vineet's plan. Jagan's is crossed out. Last write wins.

One user is easy. Now 100 users write 10 workflows a day for 60 days: 60,000 lines, and you still need to know who wrote which, and when. Worse, they do not arrive in a line. Jagan and Vineet open the app at the same minute. Both requests get a 200. Then read the file: one plan. Each request read the same old file and wrote its own version back, so whoever wrote last erased the other. The server never lied. The file just cannot hold two writers. That is a race condition, and every read and write also eats the RAM of a small rented machine until it crashes and answers 500 to everyone.

08 · The decision

## A file is enough, until people write at once

> Sketch: Two columns. A file is enough: one user, under about ten writes a day, a fixed test window, read-only pages; this curriculum serves 200 plus readers from one file, a personal site served 10,000. Rent a database: many people writing at once, backups, a copy near each user, roll back a bad write; and Vercel's disk is read-only anyway. Writing is expensive, reading is cheap.

Do not reach for a database by reflex. One user making a few writes a day for a limited test is fine on a file, and read-only sites scale on files because nobody writes, and a CDN like Vercel's copies them around the world. The need starts when your machine cannot keep up: many writers, 500s, lost lines. Then you graduate from a file to a database. Deploy [step 05](https://github.com/Siddhant-Goswami/c8-db/tree/main/05-memory-txt) to see one more reason: Vercel's file system is read-only, so the write fails with a 500.

Part 4 · Another machine

09 · The principle

## A database is a machine at an address

> Sketch: The client, your server, and now two machines on the right. GroqCloud, which thinks, and Supabase, a server holding the file of tables, which remembers, at your project on supabase.co. Your server talks to both by API: insert and select go to Supabase.

Pick a SQL database, because your model maps straight onto it: PostgreSQL, free and open source, the one OpenAI runs at 800 million users. You could host it yourself, the independent house again. With ten users, rent. Supabase is to Postgres what Vercel is to servers, free up to 50,000 monthly active users. Sign in, create an organisation and a project, save the database password, keep the default region. Then open Settings. Data API gives you one URL, API keys gives you two keys. That is all a database is from where your server stands: another machine at an address that answers the four dials. Groq thinks. Supabase remembers. Your server is a client to both.

10 · The rule, again

## Every arrow is the same four dials

> Sketch: A table. Rows: address, action, key, package. Columns: Groq, your API, Supabase. Groq: api.groq.com, POST, key required, model and messages. Your API: your app on vercel.app slash api slash diagnose, POST, no key today, workflow in and plan out. Supabase: your project on supabase.co slash rest slash v1 slash diagnoses, POST creates, GET reads, PATCH and PUT update, DELETE deletes, apikey plus Bearer with the service key on the server only, workflow_id, plan and tone.

Nothing new to learn about talking to a database. Groq, your own API and Supabase all answer the same address, action, key, package. The action is the verb: POST the first time you write, PUT to replace a row, PATCH to change part of it, DELETE to remove it, GET to read. Fill the four dials before any code.

11 · Two keys

## One key for strangers' machines, one for yours

> Sketch: Left: the anon or publishable key, for machines you do not control, like a browser, later. Right: the service_role or secret key, which bypasses every lock, kept in a server environment variable only. A padlock: Row Level Security, leave it alone today.

Two keys, two kinds of machine. The publishable key is safe in a browser only once Row Level Security is on, so it waits for later. The secret key bypasses every lock, so it lives only in your server's environment variables, next to the Groq key. Row Level Security stays untouched today. Scene 19 shows why it matters.

12 · [Step 06](https://github.com/Siddhant-Goswami/c8-db/tree/main/06-schema)

## SQL is the package language: things become tables, links become foreign keys

> Sketch: Left, schema.sql: create table diagnoses, id primary key, workflow_id references workflows(id), plan text, tone text, created_at default now(), and a final select for workflow 1 ordered by created_at. Right, each line mapped to the Lecture 6 model: create table is a thing becoming a table, primary key is the id, references is a link, the foreign key, each other line is a fact becoming a column, default now() is the memory.txt timestamp, and the last line is Aarav's Lecture 6 question as SQL.

Two machines need a common language. The API connects Vercel to Supabase. SQL connects Python to Postgres, and `schema.sql` is its package. Paste it into the SQL Editor and run it once, or build the same tables by hand in the Table Editor: New table, a column per fact with its type, Add foreign key for each link. Read it line by line against last week's three questions: a thing is a `create table`, a fact is a line inside it, a link is `references` on the many side. The type on each line is the traffic police again: send a picture into a `text` column and the database refuses. The last line is the question from Lecture 6. Designing this is the part AI cannot verify for you, so it stays your job.

13 · The tables

## Users, workflows, diagnoses: the same arrows as last week

> Sketch: Three tables. Users: id 1, Aarav. Workflows: id 1, user_id 1, the description Script Monday, shoot Tuesday, edit until Sunday. Diagnoses: id 1, workflow_id 1, plan Batch your edits, created at 17 Oct 18:40. Violet arrows from workflow_id back to workflows and from user_id back to users. The Schema Visualizer draws the same three boxes back.

Three of last week's eight tables, enough for today's product. The schema also inserts Aarav and his Monday workflow, so there is something to point at. Open the Schema Visualizer and Supabase draws your ER diagram back: the same three boxes, the same arrows. Every row in the Table Editor outlives every machine that touched it.

14 · [Step 07](https://github.com/Siddhant-Goswami/c8-db/tree/main/07-supabase-sdk)

## The cushion: what the SDK hides

> Sketch: Left, raw httpie: POST to the URL slash rest slash v1 slash diagnoses, apikey and Authorization headers, the package, then GET with workflow_id eq 1 and order created_at. Four dials every time. Right, the SDK: a cushion labelled create_client(URL, KEY), then supabase.table diagnoses insert, and select, eq workflow_id 1, order created_at. The SDK hides the address and the headers.

Lecture 5's cushion again. The SDK makes the same two calls and gives back the same rows. Ask the room what disappeared: the address and the headers, which the client object now carries for you. `sdk.py` is the cushion. `rest.py` takes it off: insert, select, update and delete with plain `requests` to `<project>/rest/v1/diagnoses`, filters like `workflow_id=eq.1` in the query string. Start with the SDK if time is short, and read the raw version once so you know what is under an error.

Part 5 · Ship it

15 · [Step 08](https://github.com/Siddhant-Goswami/c8-db/tree/main/08-supabase-api)

## The server remembers: append becomes insert, the question becomes a route

> Sketch: Two routes enter your server on Vercel: POST slash api slash diagnose, and GET slash api slash workflows slash 1 slash diagnoses. The server calls GroqCloud to think and Supabase to insert a row and to select where and order by. Below: append a line becomes insert a row, the Lecture 6 question becomes a route. workflow_id 1 is hardcoded on purpose; scene 19 opens on that lie.

Step 05's four file lines become one insert. `diagnose` and the FastAPI route do not change: swap the storage without touching the business logic, and tell your LLM that up front or it will tangle them. The select from the bottom of the schema file becomes a second route, and its address names the thing, exactly as Lecture 6 scene 21 promised. Locally the keys come from `.env`, copied from `.env.example`. On Vercel, add `SUPABASE_URL` and `SUPABASE_SERVICE_KEY` under Environment Variables with the exact same names, and deploy. Gradio from step 04 keeps working without a change. Every diagnosis is filed under workflow 1 for now, and scene 19 comes back to that lie.

16 · [Step 08, the page](https://github.com/Siddhant-Goswami/c8-db/tree/main/08-supabase-api/public)

## Rip off Gradio: a text box, a button, one fetch

> Sketch: Left, a Gradio window: a text box and a Diagnose button. All it was hiding: a text box, a button, one POST. An arrow, becomes. Right, public slash index.html: a textarea, a button, and fetch slash api slash diagnose with method POST and a body of workflow. fetch is requests.post in the browser. No key in the page. Same origin, same project, so CORS never comes up.

Gradio was hiding three things. Write them yourself: a text box, a button, and one fetch to your own address with the workflow as the package. Read the fetch against the dials: address, action, package, and no key. The page sits in `08-supabase-api/public/`, in the same Vercel project as the API, and lists the saved plans with a second fetch. Same project means one origin, so CORS never comes up. The last debt, a UI that only ran on your laptop, is paid.

17 · The HLD

## Four machines, four jobs

> Sketch: Four dashed zones. Aarav's machine: his laptop runs plain HTML with one fetch and no key. Vercel: your function with two environment variables, GROQ_API_KEY and SUPABASE_SERVICE_KEY; it exists only while it answers. GroqCloud: a GPU, it thinks. Supabase: a server holding the tables, it remembers, at your project on supabase.co. Brackets: UI week 1, API week 2, database weeks 3 and 4.

The whiteboard from Lecture 6, redrawn with today's machines. Four machines now, and the design gets a little busier every week, but every box has a reason you can name. Aarav's browser runs plain HTML. Your Vercel function exists only while it answers, and it is the only machine holding keys. Groq thinks. Supabase remembers. Every piece lives where it does for a reason: size, survival, privacy.

18 · Proof

## Five checks, in debt order

> Sketch: Five rows. 1, type a workflow on the live page, then GET the list: one row. 2, refresh: still one row, the Lecture 6 debt is paid. 3, change a comment and deploy again: still one row, the file problem is fixed. 4, open Network and send: only your URL, no Groq key and no Supabase key, the Lecture 5 debt is paid. 5, swap URLs with a partner: they get a plan, refresh, search for a key, and post verified.

Done equals: a classmate opens your URL, gets a plan, refreshes, and the plan is still there. They search the Network tab and find no key. Each check closes one debt we opened on the way here, in the order we opened them.

19 · Enforcement

## Whose row is this?

> Sketch: Mira's laptop sends GET slash api slash workflows slash 1 slash diagnoses to your server. The server reads from Supabase and returns Aarav's plans, every one, with no password asked. Whose row is this? Row Level Security: you read only the rows where auth.uid() is the owner.

Mira joins and reads Aarav's plans without a password. So would a bug that gave both of them id 1, or an attacker with one `select *` who wants to sell your data. Types are policed already. Who reads which row is not. Pydantic was policy plus enforcement for the API. Row Level Security is the same for rows: a policy, written in SQL, that returns only the rows whose owner matches `auth.uid()`, the id Supabase gives each signed-in user.

It needs login. In Supabase's Authentication tab, start with the email provider. Google, Apple and the rest carry third-party costs. RLS also blocks injected queries, because they arrive without a matching UID. It is the advanced step: store first, then add RLS for signed-in users. The [Supabase RLS guide](https://supabase.com/docs/guides/database/postgres/row-level-security) has the policies.

20 · Your turn

## Five steps, then a classmate says "verified"

> Sketch: Six cards. Split, from Lecture 7: a route on Vercel, Gradio local, no key. Type your model: every table, references on every _id. Two verbs: one insert route, one select with where and order by. Strip Gradio: public slash index.html with one fetch, in the same project. Get verified: a classmate posts verified with your URL. Rules: httpie before the SDK, keys out of HTML and screenshots.

Your own app, through the same eight steps of the [repository](https://github.com/Siddhant-Goswami/c8-db). Type the model you drew in the Modelling Lab, with a pointer on every many side. Ask an LLM to explain errors, not to write your `create table`. Done is not a screenshot. Done is a classmate's "verified" next to your URL.

A database is a machine at an address. SQL is its package.Before this: [Lecture 7 notes](https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/notes), [Lecture 6 on a whiteboard](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/whiteboard) and its [notes](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes).
