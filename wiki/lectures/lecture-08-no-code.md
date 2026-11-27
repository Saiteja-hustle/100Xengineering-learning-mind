---
title: Lecture 8, no-code track: End to end MVP build and deploy
summary: Lecture 8, no-code track (Sat 17 Oct 2026): the salon app on Supabase with RLS and CRUD, then live with Git, GitHub and Vercel; two tests, environment variables, appointment 2041.
updated: 2026-11-27
written_by: Claude (Fable 5.2)
approved_by: Siddhant, 2026-11-27
---

# Lecture 8, no-code track: End to end MVP build and deploy

Lecture 8, "End to end MVP build and deploy", was on Sat 17 Oct 2026, a separate practical. No-code track tools: Antigravity, Supabase, Vercel. [Sheet, no-code track](../../raw/sheet/no-code-track.md#sat-17-oct-2026--8-end-to-end-mvp-build-and-deploy)

The room proved the app really reads and writes Supabase, then put it online with Git, GitHub and Vercel, and tested the live link. [Notes](../../raw/lectures/lecture-08-notes-no-code.md#from-localhost-to-a-live-link)

## What happened, in order

- "Who are you?" is authentication. "What are you allowed to do?" is authorization. Supabase answers the second with row level security (RLS): rules on the rows of a table, each rule a policy. Turning RLS on is not enough: you also have to write the policies. [Notes, 01](../../raw/lectures/lecture-08-notes-no-code.md#01-who-you-are-and-what-you-may-touch)
- The salon booking app needs four tables: customers, stylists, services and appointments. [Notes, 02](../../raw/lectures/lecture-08-notes-no-code.md#02-connect-the-salon-app-keep-the-design)
- Antigravity asks for the project URL and the publishable key. The secret key (the service role key) skips your policies: never put it in front-end code. [Notes, 02](../../raw/lectures/lecture-08-notes-no-code.md#02-connect-the-salon-app-keep-the-design)
- Create, read, update, delete: CRUD. Most real apps cancel with a soft delete: the row stays and its status changes from booked to cancelled. [Notes, 03](../../raw/lectures/lecture-08-notes-no-code.md#03-four-things-you-can-do-to-a-row)
- Two tests. App to table: change something in the app, check the row in Supabase. Table to app: insert a row by hand in Supabase, see it in the app. Then refresh. [Notes, 04](../../raw/lectures/lecture-08-notes-no-code.md#04-is-the-screen-telling-the-truth)
- localhost:3000 means "this computer". Deploying puts the same app at an address that opens anywhere: "GitHub stores the code. Vercel runs the app. Supabase stores the data." [Notes, 05](../../raw/lectures/lecture-08-notes-no-code.md#05-localhost-is-only-your-laptop)
- Git keeps one repository with a history of commits: `git status`, `git add` and `git commit`, then `git push`. .gitignore lists what Git must leave out: keys, passwords, node_modules. [Notes, 06](../../raw/lectures/lecture-08-notes-no-code.md#06-final-final-new-final-fixed)
- A private repository can still be deployed as a public app. A secret key found on GitHub stays in the history: make a new key in Supabase. [Notes, 07](../../raw/lectures/lecture-08-notes-no-code.md#07-inspect-first-then-push)
- `npm install`, then `npm run build`, on your laptop first. Then Vercel: Continue with GitHub, import the repository, check what it detected, deploy. After this, every push publishes again. [Notes, 08](../../raw/lectures/lecture-08-notes-no-code.md#08-build-it-then-hand-it-to-vercel)
- The live page loads but nothing saves, because the .env file stayed on your laptop. Add the Supabase project URL and the publishable key under Environment Variables in Vercel, names matching letter for letter, then redeploy. [Notes, 09](../../raw/lectures/lecture-08-notes-no-code.md#09-a-live-link-is-not-a-working-product)

## Numbers to remember

- The instructor's rule of thumb: Supabase is enough up to about 10,000 daily active users. [Notes, 02](../../raw/lectures/lecture-08-notes-no-code.md#02-connect-the-salon-app-keep-the-design)
- Appointment 2041 moves from Thursday 4 PM to Friday 11 AM. The ID is the same; only the time changed. [Notes, 03](../../raw/lectures/lecture-08-notes-no-code.md#03-four-things-you-can-do-to-a-row)
- A live app can fail in four places: the build, the Vercel settings, while running, the back end. [Notes, 09](../../raw/lectures/lecture-08-notes-no-code.md#09-a-live-link-is-not-a-working-product)

## Words it introduced

- Authentication: "Checking who you are, usually with an email and password." [Notes, 09](../../raw/lectures/lecture-08-notes-no-code.md#09-a-live-link-is-not-a-working-product)
- Commit: "A checkpoint: a set of changes saved in the history with a message." [Notes, 09](../../raw/lectures/lecture-08-notes-no-code.md#09-a-live-link-is-not-a-working-product)
- Environment variable: "A value the app needs, such as the Supabase URL, kept outside the code." [Notes, 09](../../raw/lectures/lecture-08-notes-no-code.md#09-a-live-link-is-not-a-working-product)

## After the lecture

- Deploy the salon app or your own, tonight. Send the link to one person who did not build it, ask them to book an appointment, then check the row in Supabase. [Notes, 10](../../raw/lectures/lecture-08-notes-no-code.md#10-your-turn-ship-it-then-the-hackathon)
- The hackathon: pick one problem and build it solo. It closes on Tuesday 20 October at 9 PM. [Notes, 10](../../raw/lectures/lecture-08-notes-no-code.md#10-your-turn-ship-it-then-the-hackathon)

## Pages

- Notes, no-code track: https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/notes-no-code [Notes](../../raw/lectures/lecture-08-notes-no-code.md#from-localhost-to-a-live-link)

See also: [Lecture 8, code track](lecture-08.md), [Hackathon](hackathon.md), [RLS](../concepts/rls.md), [CRUD](../concepts/crud.md), [Deploy](../concepts/deploy.md), [Repository, commit and push](../concepts/repository.md), [Environment variable](../concepts/environment-variable.md), [PostgreSQL](../concepts/postgresql.md), [Create a Supabase project and tables](../how-to/create-a-supabase-project-and-tables.md)
