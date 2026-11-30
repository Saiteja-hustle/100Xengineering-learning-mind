# The 100x brain

Everything Cohort 8 has been taught, as one folder of plain files. An LLM can read it. A person can check it.

Ask it a question about the course and it answers from a page. The page names the source it came from, so you can check the answer yourself.

**Where it stands on 27 Nov 2026:** 136 course pages and the curriculum sheet are in as sources, about 125,000 words (`raw/README.md` lists them), with 136 wiki pages written from them. `log.md` has one line for every change.

## How it works

Three steps, always in this order.

1. **Sources go in.** Every published page of the course is copied into `raw/`. Nobody edits those copies, not an LLM and not a person.
2. **An LLM writes.** It reads the sources and writes short pages in `wiki/`: one per lecture, one per idea. Every line ends with a link to its source.
3. **A person approves.** Each change is a commit. A person reads it before it is kept, and can undo it.

```
 the course site          this folder
 ───────────────          ─────────────────────────────────────────────
 published pages  ──▶  raw/  ──▶  wiki/  ──▶  index.md  ──▶  an answer,
 the sheet             copied,     an LLM     one line        with its
                       never       writes,     per page,       source
                       edited      a person    read first
                                   approves
                                       ▲                          │
                                       └──── gaps.md ◀── "not known"
```

To answer, the LLM does not read every page. It reads `index.md`, opens the few pages it needs, and answers from them.

If the answer is not there, it says "not known" and the question goes into `gaps.md`. The next write fixes it. That is how the brain grows.

## What is in the folder

| Path | What it is | Who writes it |
| --- | --- | --- |
| `AGENTS.md` | The rules. Any tool that opens this folder reads them first | A person |
| `index.md` | One line per wiki page. Read first, every time | An LLM, approved by a person |
| `log.md` | One dated line per change | Whoever made the change |
| `gaps.md` | Questions the brain could not answer | Whoever asked |
| `raw/` | The sources: lecture notes, the first-principles course, practice sets, the curriculum sheet | Only `tools/ingest.py` |
| `wiki/` | Pages written from the sources: `lectures/`, `concepts/`, `threads/`, `how-to/`, `course/` | An LLM, approved by a person |
| `decisions/` | Why the course is taught the way it is. One dated file per decision | A person |
| `eval/` | Questions with known answers, and the score after each change | A person writes the questions |
| `tools/` | `ingest.py` copies pages into `raw/`. `lint.py` checks every wiki page and rebuilds `index.md`. `pack.py` cuts pages into sections for the server (it can still write the old packed file) | A person |
| `server.py`, `requirements.txt` | The address: a FastMCP server over these files, redeployed on every push to `main` | A person |

## The rules, in short

The full list is in [AGENTS.md](AGENTS.md).

- Read `index.md` first.
- Never edit `raw/`.
- Every claim names its source.
- Date every page. Replace a line that is no longer true, and keep the old one.
- Say "not known" when the pages do not hold the answer.
- An LLM proposes. A person approves.

## What counts as a source

A page goes into `raw/` when it is published, the curriculum map links to it, its lecture has been taught, and it has prose to read. `raw/README.md` lists every page that is in, and every page that is left out with the reason.

## Three ways to use it

| Way in | What you do |
| --- | --- |
| Browse | Open [index.md](index.md) here on GitHub and click through. Every line of a wiki page links to its source |
| Ask, by hand | Paste [index.md](index.md) into any chat with an LLM, with your question. It names a page. Open that page, paste it, and it answers |
| Ask, through the address | Give your chat app the brain's address, the way you added the sheet's server in Lecture 11, and ask a question |
| Copy | Start your own from [my-brain](https://github.com/Siddhant-Goswami/my-brain), a blank template with the same folders and rules |

The address:

```
https://100x-brain.fastmcp.app/mcp
```

It has three tools, all read only: `read_index`, `open_page` and `search`. The same brain as plain text, for a chat that opens a pasted link instead of connecting: `https://100x-brain.fastmcp.app/` (the index), `/?page=wiki/threads/schedule.md`, `/?q=some+words`.

`server.py` is the server. It reads the files in this folder when it starts. It runs on FastMCP Gateway (horizon.prefect.io, entrypoint `server.py:mcp`), which redeploys on every push to `main`: what is on `main` is what the address serves, two to three minutes later. The old address, `https://100x-curriculum.vercel.app/api/brain`, forwards here. Run it locally with `pip install -r requirements.txt` and `python3 server.py` (http://localhost:8000/mcp).

What the address records: every call is sent to the course's PostHog project as a `brain_call` event (tagged `site: 100x-brain`) with the tool, the search words or the page opened, what came back (`found`, `hits`, `top_paths`), whether it came through an MCP connection or a pasted link (`via`), and the app's name (`client`, `user_agent`). No names and no IP addresses. Searches with `found = false` are questions the brain could not answer: read them before adding pages. Set `POSTHOG_KEY=off` to turn it off; it is off on localhost.

Your own brain does not copy the course notes. It keeps your files, and asks this one about the course.

## Does it work?

`eval/` holds 17 questions with known answers, written before the first wiki page. The same LLM answers them three ways, and rules mark the answers. The table is in [eval/scores.md](eval/scores.md).

## Keeping it current

```
python3 tools/ingest.py      # take in new and changed course pages
python3 tools/lint.py        # check every wiki page against the rules, rebuild index.md
python3 eval/run.py brain    # score the 17 questions again
git push                     # the address redeploys from main
```

`ingest.py` needs the course site's repo next to this one, and `pip install beautifulsoup4`. A second run on an unchanged site changes nothing.
