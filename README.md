# The 100x brain

Everything Cohort 8 has been taught, as one folder of plain files. A model can read it. A person can check it.

Ask it a question about the course and it answers from a page. The page names the source it came from, so you can check the answer yourself.

**Where it stands on 27 Nov 2026:** the sources are in: 126 course pages and the curriculum sheet, about 102,000 words (`raw/README.md` lists them). The wiki is next. `log.md` has one line for every change.

## How it works

Three steps, always in this order.

1. **Sources go in.** Every published page of the course is copied into `raw/`. Nobody edits those copies, not a model and not a person.
2. **A model writes.** It reads the sources and writes short pages in `wiki/`: one per lecture, one per idea. Every line ends with a link to its source.
3. **A person approves.** Each change is a commit. A person reads it before it is kept, and can undo it.

```
 the course site          this folder
 ───────────────          ─────────────────────────────────────────────
 published pages  ──▶  raw/  ──▶  wiki/  ──▶  index.md  ──▶  an answer,
 the sheet             copied,     a model     one line        with its
                       never       writes,     per page,       source
                       edited      a person    read first
                                   approves
                                       ▲                          │
                                       └──── gaps.md ◀── "not known"
```

To answer, the model does not read every page. It reads `index.md`, opens the few pages it needs, and answers from them.

If the answer is not there, it says "not known" and the question goes into `gaps.md`. The next write fixes it. That is how the brain grows.

## What is in the folder

| Path | What it is | Who writes it |
| --- | --- | --- |
| `AGENTS.md` | The rules. Any tool that opens this folder reads them first | A person |
| `index.md` | One line per wiki page. Read first, every time | A model, approved by a person |
| `log.md` | One dated line per change | Whoever made the change |
| `gaps.md` | Questions the brain could not answer | Whoever asked |
| `raw/` | The sources: lecture notes, the first-principles course, practice sets, the curriculum sheet | Only `tools/ingest.py` |
| `wiki/` | Pages written from the sources: `lectures/`, `concepts/`, `threads/`, `how-to/` | A model, approved by a person |
| `decisions/` | Why the course is taught the way it is. One dated file per decision | A person |
| `eval/` | Questions with known answers, and the score after each change | A person writes the questions |
| `tools/` | `ingest.py` copies pages into `raw/`. `lint.py` checks every wiki page against the rules and rebuilds `index.md` | A person |

## The rules, in short

The full list is in [AGENTS.md](AGENTS.md).

- Read `index.md` first.
- Never edit `raw/`.
- Every claim names its source.
- Date every page. Replace a line that is no longer true, and keep the old one.
- Say "not known" when the pages do not hold the answer.
- A model proposes. A person approves.

## What counts as a source

A page goes into `raw/` when it is published, the curriculum map links to it, its lecture has been taught, and it has prose to read. `raw/README.md` lists every page that is in, and every page that is left out with the reason.

To take in the latest pages:

```
python3 tools/ingest.py
```

It needs the course site's repo next to this one, and `pip install beautifulsoup4`. A second run on an unchanged site changes nothing.

## Three ways to use it

| Way in | What you do | Ready? |
| --- | --- | --- |
| Browse | Open `index.md` here on GitHub and click through | When the wiki is written |
| Ask | Give the brain's address to your chat app and ask a question | Not built yet |
| Copy | Start your own brain from a blank template with the same folders and rules | Not built yet |

Your own brain does not copy the course notes. It keeps your files, and asks this one about the course.
