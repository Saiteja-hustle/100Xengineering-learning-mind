---
title: Lecture 7, no-code track: Connect backend to database
summary: Lecture 7, no-code track (Fri 16 Oct 2026): the MERN stack as a restaurant, a salon booking that vanishes on refresh, four tables, a to-do app connected to Supabase from Antigravity in eight steps.
updated: 2026-11-27
written_by: Claude (Fable 5.2)
approved_by: Siddhant, 2026-11-27
---

# Lecture 7, no-code track: Connect backend to database

Lecture 7 for the no-code track, "Connect backend to database", was on Fri 16 Oct 2026. Tools: Antigravity, Supabase. [No-code track sheet](../../raw/sheet/no-code-track.md#fri-16-oct-2026--7-connect-backend-to-database)

The room named the parts of a full app, watched a booking vanish on refresh, and connected a to-do app to Supabase. [Notes](../../raw/lectures/lecture-07-notes-no-code.md#make-the-app-remember)

## What happened, in order

- Learn the names, skip the code: HTML, JavaScript, Node.js and Express, React. Add MongoDB and the first letters give the MERN stack. [Notes 01](../../raw/lectures/lecture-07-notes-no-code.md#01-learn-the-names-skip-the-code)
- The app as a restaurant: React is the dining area, Express the traffic controller, Node.js the kitchen, the database the storeroom, an API the order slip. [Notes 02](../../raw/lectures/lecture-07-notes-no-code.md#02-the-app-as-a-restaurant)
- Plain JavaScript is the waiter who never wrote the table number. TypeScript is the rulebook; ask your coding tool for it. [Notes 03](../../raw/lectures/lecture-07-notes-no-code.md#03-the-waiter-who-forgot-the-table)
- One click goes all the way round: React, Express, Node.js, the database, and back. Create is POST, read is GET, update is PUT, delete is DELETE. [Notes 04](../../raw/lectures/lecture-07-notes-no-code.md#04-one-click-all-the-way-round)
- Two folders, client and server. "There is no database folder." [Notes 05](../../raw/lectures/lecture-07-notes-no-code.md#05-where-the-files-live)
- The salon prototype says "appointment saved" and a refresh wipes it. "A beautiful UI is not the product. The product remembers." [Notes 06](../../raw/lectures/lecture-07-notes-no-code.md#06-refresh-and-the-booking-is-gone)
- The salon keeps four tables: customers, stylists, services, appointments. Every row gets an ID that never changes. [Notes 07](../../raw/lectures/lecture-07-notes-no-code.md#07-four-lists-the-salon-keeps)
- Supabase holds the tables. Antigravity asks for your project URL and key, then hands you SQL to run in the SQL editor in Supabase. [Notes 08](../../raw/lectures/lecture-07-notes-no-code.md#08-connect-a-to-do-app-to-supabase)
- Prove it from both sides: an item added in the app appeared as a row in Supabase, and a change inside Supabase showed in the app. [Notes 09](../../raw/lectures/lecture-07-notes-no-code.md#09-prove-it-is-connected)

## Numbers to remember

- React, 2013, started at Facebook. [Notes 01](../../raw/lectures/lecture-07-notes-no-code.md#01-learn-the-names-skip-the-code)
- "An appointment stores three IDs and a time. It copies no names." [Notes 07](../../raw/lectures/lecture-07-notes-no-code.md#07-four-lists-the-salon-keeps)
- The screen may say "saved" only after step 5 comes back, the database's response. [Notes 06](../../raw/lectures/lecture-07-notes-no-code.md#06-refresh-and-the-booking-is-gone)
- Find the project URL and key under Project settings, then API keys. [Notes 08](../../raw/lectures/lecture-07-notes-no-code.md#08-connect-a-to-do-app-to-supabase)
- Supabase uses Postgres, and only that one; the slides used MongoDB. [Notes 09](../../raw/lectures/lecture-07-notes-no-code.md#09-prove-it-is-connected)

## Words it introduced

- Back end: "The side on the server that does the work on each request." [Notes 09](../../raw/lectures/lecture-07-notes-no-code.md#09-prove-it-is-connected)
- MERN stack: MongoDB, Express, React and Node.js, used together. [Notes 09](../../raw/lectures/lecture-07-notes-no-code.md#09-prove-it-is-connected)
- Component: "One reusable block of the screen, like a like button." [Notes 09](../../raw/lectures/lecture-07-notes-no-code.md#09-prove-it-is-connected)
- State: "What is true about a component right now, like liked or not liked." [Notes 09](../../raw/lectures/lecture-07-notes-no-code.md#09-prove-it-is-connected)
- Props: "The instructions you hand a component." [Notes 09](../../raw/lectures/lecture-07-notes-no-code.md#09-prove-it-is-connected)
- TypeScript: "JavaScript with a rulebook that checks the details before the code runs." [Notes 09](../../raw/lectures/lecture-07-notes-no-code.md#09-prove-it-is-connected)
- CRUD: "Create, read, update, delete: the four things an app does to its data." [Notes 09](../../raw/lectures/lecture-07-notes-no-code.md#09-prove-it-is-connected)
- Toast message: "A small message that pops up in a corner to say what happened." [Notes 09](../../raw/lectures/lecture-07-notes-no-code.md#09-prove-it-is-connected)

## After the lecture

- First finish the to-do app from section 08, and test it the way section 09 does. [Notes 10](../../raw/lectures/lecture-07-notes-no-code.md#10-your-turn-connect-your-salon-app)
- Then open your salon booking app in Antigravity and type "Connect my app to Supabase." [Notes 10](../../raw/lectures/lecture-07-notes-no-code.md#10-your-turn-connect-your-salon-app)
- Book an appointment, refresh, and look for the row in Supabase. [Notes 10](../../raw/lectures/lecture-07-notes-no-code.md#10-your-turn-connect-your-salon-app)
- Treat the secret key on that Supabase page like your Groq key. [Notes 08](../../raw/lectures/lecture-07-notes-no-code.md#08-connect-a-to-do-app-to-supabase)
- Next: a closer look inside Supabase, then your app goes live on Vercel. [Notes 10](../../raw/lectures/lecture-07-notes-no-code.md#10-your-turn-connect-your-salon-app)

## Pages

- No-code notes: https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/notes-no-code [source](../../raw/lectures/lecture-07-notes-no-code.md)

See also: [Lecture 7, code track](lecture-07.md), [Lecture 5, no-code track](lecture-05-no-code.md), [CRUD](../concepts/crud.md), [Key](../concepts/key.md), [PostgreSQL](../concepts/postgresql.md), [Create a Supabase project and tables](../how-to/create-a-supabase-project-and-tables.md), [Decide what your app stores](../how-to/decide-what-your-app-stores.md)
