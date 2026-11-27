---
title: CRUD
summary: Create, Read, Update, Delete, the four actions on anything stored, spelled POST, GET, PUT or PATCH, DELETE. Derived in Lecture 4.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# CRUD

CRUD is Create, Read, Update, Delete: the four things you can do to anything stored. On the wire, each is spelled as an HTTP method. [Lecture 4 notes, 04](../../raw/lectures/lecture-04-notes.md#04-the-crud-quiz-create-read-update-delete)

## How Lecture 4 got there

- In Round Three, a sentence with no action named came back "400 Which action? CREATE READ UPDATE DELETE". [Lecture 4 notes, 02](../../raw/lectures/lecture-04-notes.md#02-round-three-the-machine-that-answers-in-codes)
- The game's actions were those four words, and the CRUD quiz then sorted Aarav's actions into them. [Lecture 4 notes, 04](../../raw/lectures/lecture-04-notes.md#04-the-crud-quiz-create-read-update-delete)

## The spelling

- Create is POST, Read is GET, Update is PUT or PATCH, Delete is DELETE. [Lecture 4 kit, 6](../../raw/lectures/lecture-04-kit.md#6-words-you-will-meet)
- PUT replaces the whole thing; PATCH changes part of it. [Lecture 4 notes, 04](../../raw/lectures/lecture-04-notes.md#04-the-crud-quiz-create-read-update-delete)
- Opening the page of past diagnoses is a Read: GET /diagnoses. [Lecture 4 notes, 04](../../raw/lectures/lecture-04-notes.md#04-the-crud-quiz-create-read-update-delete)
- Submitting the Friday workflow for the first time is a Create: POST /workflows. [Lecture 4 notes, 04](../../raw/lectures/lecture-04-notes.md#04-the-crud-quiz-create-read-update-delete)
- Removing an old workflow is a Delete: DELETE /workflows/7. [Lecture 4 notes, 04](../../raw/lectures/lecture-04-notes.md#04-the-crud-quiz-create-read-update-delete)

## Google search versus asking an LLM

- A Google search is a GET: the pages already sit in Google's index, and nothing new is stored. [Lecture 4 notes, 04](../../raw/lectures/lecture-04-notes.md#google-search-versus-asking-an-llm)
- Asking a model is a POST: a new reply is added that did not exist before, and the prompt travels in the body because it can be long and private. [Lecture 4 notes, 04](../../raw/lectures/lecture-04-notes.md#google-search-versus-asking-an-llm)
- So generation is a Create, and Create is spelled POST. [Lecture 4 notes, 04](../../raw/lectures/lecture-04-notes.md#google-search-versus-asking-an-llm)

## What it is used for

- Designing your own API in the practice set: every action must be one of Create, Read, Update, Delete, spelled with the matching method. [Practice set, 04](../../raw/practice/lecture-04-practice-set.md#04-deliverable-5-design-your-api)
- Addresses are nouns (`/workflows`), not verbs (`/getWorkflow`). [Practice set, 04](../../raw/practice/lecture-04-practice-set.md#04-deliverable-5-design-your-api)
- REST gave nouns as addresses and CRUD as the shared verbs; CRUD is a term from 1983 and comes back in Lecture 6, where a database does the same four things to a table. [The Wire, rung 5](../../raw/lectures/lecture-04-the-wire.md#rung-5-fifty-companies-fifty-words)

## Common mistake

- Companies do not always follow the convention; for any app, its real traffic is the truth. [Lecture 4 notes, 04](../../raw/lectures/lecture-04-notes.md#04-the-crud-quiz-create-read-update-delete)
- A 405 means the door exists but does not take that action: ask which CRUD action you mean first, then spell it. [Troubleshooting, 02](../../raw/lectures/lecture-04-troubleshooting.md#02-the-errors-you-should-expect)

See also: [Lecture 4](../lectures/lecture-04.md), [Request](request.md), [Status code](status-code.md)
