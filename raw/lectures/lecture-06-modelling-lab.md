---
title: The Modelling Lab
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab
file: c8/module-2/lecture-06-databases-and-domain-modelling/playgrounds/modelling-lab.html
lecture: 6
about: Lecture 6 · Databases and domain modelling · Practice lab
taken: 2026-11-27
site_commit: 4fd0f0d
words: 959
---

# The Modelling Lab

What is worth storing? Seven levels answer it, first for Aarav and then for your app.

About 2 hoursNothing to installSaves on this device

Where you are

You built the app. Aarav is your user. On Monday he gets a plan, and on Tuesday the app has forgotten it. Three questions decide what is worth storing. Each answer is a brick that sits on the one before.

> Sketch: Three bricks, each built on the one before. One, things: what are the things worth storing? A message becomes a block, a table. Two, facts: what does each thing have? Who, what and when snap onto the message block as its columns. Three, links: how do they connect? A conversation_id plate joins the chat block to the message block: a pointer.

Three questions, three bricks

You cannot list a thing's facts before you have the thing, or connect two things before both exist. Levels 1 to 3 add one brick each to Aarav's board, Level 4 adds files, Level 5 tests the finished board, and Levels 6 and 7 use the same bricks on new apps.

## L1 What are the things worth storing?

thingsfactslinks

Start from Aarav's own words. Every noun is a candidate. The test: can the app **create** one, **read** it, **update** it and **delete** it on its own, and can there be many? Then it is a thing and gets its own block. A word that only describes a thing is a fact.

## L2 What does each thing have?

thingsfactslinks

To fill a block, ask what you would need to write down to recreate one. `memory.txt` already answered it for a message: who said it, what they said, and when. Each answer is a fact, and each fact becomes a **column** on its block.

Aarav's board · brick 2

## L3 How do they connect?

thingsfactslinks

Your blocks hold facts, but they do not know about each other. To connect two blocks, a row in one must point at a row in the other. Every link comes down to two questions, asked both ways. The answers give the link its **shape**, and the shape says where the pointer goes.

> Sketch: Three shapes. One-to-many: many messages per chat, yes; many chats per message, no; the pointer goes on the many side. Many-to-many: many tools per workflow, yes; many workflows per tool, yes; a third block holds the pairs. One-to-one: no and no; maybe it is one block.

Two questions, three shapes

One-to-many is most of every model. When both answers are yes, neither block can hold one pointer, so a third block holds one row per pairing. One-to-one is rare: often the two blocks are really one.

## L4 Rows or files?

thingsfactslinksfiles

A cell holds a value you can type. Some things Aarav's app keeps are bytes: images, documents, audio. They go in **file storage**, and a row keeps the link. On your HLD both live in the storage box.

Aarav's board · the held block

## L5 Can the model answer?

thingsfactslinksfiles

The same board with every brick in, drawn only from your own placements. A model is done when it can answer what the product must ask, so the boss level asks.

## L6 The Arena 0 / 6 done

> Sketch: Six brief cards and the brick each one drills. Aarav's app: all three. The pet clinic: links, one-to-many. The music library: things, thing or fact. The corner bakery: links, a third block. University grades: facts, the fact of a pairing. Hospital: things, history is a row.

Same bricks, new worlds

Six briefs, one brick each, starting with the app you are building. From here on a block is called a **table**, because that is what it becomes next week. Open a brief, build the tables, then check them. Done means every structural check is a tick; the column suggestions are extras.

## L7 Your model

The same three bricks, pointed at the app on your HLD. What you build here goes in its storage box. No app yet? Load Aarav's model and add one table of your own.

In one line, what does your app do?

Three questions your data must answer. Whatever they need is worth storing.

1 2 3

> Sketch: The three bricks again, with the test for each. Things: can the app create, read, update and delete it on its own, and can there be many? It becomes a table. Facts: what you need to recreate one. They become columns. Links: ask one or many, both ways. The answer gives a pointer on the many side, or a third block.

The three bricks, for your app

pointers go on the many side

### Rows or files, for your app

Which files does your app store, and which column holds the link to each?Write "none" if your app stores no files. That is a valid answer.

### The bridge, for your app

Your Lecture 4 API table, with a table name written beside every addressOne address per line. If an address has no table, say what it does instead.

### Before calling it done

- My tables can answer question 1Follow the arrows that answer it.
- My tables can answer question 2
- My tables can answer question 3
- Every pointer is on the many side, and every many-to-many has a third block
- I tried to create a wrong state and the model refuses itA message with no conversation, two plans overwriting each other, the same pairing twice.

You cannot store what you cannot describe.Write these tables into your HLD's storage box, then [submit the practice set](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/practice-set#s03). Next week: these tables become real storage, and a row survives a refresh.
