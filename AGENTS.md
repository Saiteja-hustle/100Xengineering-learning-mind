# The rules

This folder is the 100x brain: what Cohort 8 has been taught, as plain files.
Every model that works here follows these rules. So does every person.

## When you answer a question

1. Read `index.md` first. It has one line per wiki page.
2. Open only the pages you need. If a wiki page is not enough, open the source it links to in `raw/`.
3. Answer only from what you opened. After each fact, name the file and the section it came from.
4. If the pages do not hold the answer, say "not known". Do not guess. Add the question to `gaps.md` with today's date.
5. If two pages disagree, say so and show both. For dates and lecture titles, `raw/sheet/` wins. For everything else, the page taken in later wins. A lecture that has notes has been taught, whatever the sheet's Status column says.
6. This brain knows the course. It knows nothing about the person asking. A question about them is "not known" here.

## When you write

1. Never change a file in `raw/`. Only `tools/ingest.py` writes there.
2. A model writes in `wiki/`, `index.md`, `gaps.md` and `log.md`. People write `decisions/`, `eval/` and this file.
3. Every paragraph and every list line ends with a link to its source: the file in `raw/` and the section. No source, no line.
4. Copy numbers, dates, names and quoted words exactly as the source has them.
5. Use the course's own words. If a lecture gave an idea a name, use that name and say which lecture.
6. Do not name a learner. Write "a learner".
7. Save only what clears the bar: it is not obvious, it will still be true next week, and it helps answer a learner's question.
8. Make small edits. Change the lines that need it. Never rewrite a whole page. Keep a page to 600 words or fewer.
9. Replace, do not erase. When a line stops being true, keep it and mark it: `Replaced on 2026-12-04 by the line below.`
10. Date every page: `updated:` at the top, changed on every edit.
11. Give every page a `summary:` line. `tools/lint.py` builds `index.md` from those lines, one per page, and keeps it under 200 lines.
12. Add one dated line to `log.md` for every change: what changed, who wrote it, who approved it.
13. Run `python3 tools/lint.py` before you propose a change. It checks these rules. Fix what it finds.
14. Propose, do not publish. Leave your change as a commit for a person to read. A person pushes.

## The shape of a wiki page

```
---
title: The golden set
summary: Questions whose right passage you already know, used to score a search. Lecture 14.
updated: 2026-11-27
written_by: the model's name
approved_by:
---

# The golden set

One or two sentences that answer "what is it?".

- One fact per line. [Lecture 14 notes, 03](../../raw/lectures/lecture-14-notes.md#03-search-by-shared-words)
- The next fact. [Lecture 10 notes, 05](../../raw/lectures/lecture-10-notes.md#05-...)

See also: [Recall at 3](recall-at-3.md)
```

`approved_by` stays empty until a person has read the page.

## Where pages go

| Folder | One page per |
| --- | --- |
| `wiki/lectures/` | Lecture: what was asked, what was built, the numbers, the words it introduced |
| `wiki/concepts/` | Idea the course derived |
| `wiki/threads/` | Thing that runs across lectures, such as the scoreboards or Aarav's app |
| `wiki/how-to/` | Procedure, such as getting a key or deploying |
| `wiki/course/` | Chapter of the first-principles course, From Sand to Language Models |
