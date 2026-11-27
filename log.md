# Log

One line per change, newest first: date · what changed · who wrote it · who approved it.

- 2026-11-27 · Siddhant read the wiki and approved it as it stands. `approved_by` set on all 126 pages. Packed again for the address · Claude (Fable 5.2), asked by Siddhant · approved by: Siddhant
- 2026-11-27 · Scored the 17 questions three ways on Claude Sonnet 5.5, three runs each: the LLM alone 4, search 7, the brain 17. One marking rule was fixed after the first marking (it missed the plural "Lectures 10"); before the fix the brain was 16. The first attempt, on Groq's free tier, ran out of daily tokens and is kept in `eval/runs/groq-free-tier/` · Claude (Fable 5.2) · approved by: not yet
- 2026-11-27 · Packed the pages for the address (`tools/pack.py`): three read-only tools at `/api/brain` · Claude (Fable 5.2) · approved by: not yet
- 2026-11-27 · Wrote the wiki from `raw/`: 126 pages (17 lecture pages, 71 ideas, 20 how-tos, 9 across lectures, 9 course chapters). `tools/lint.py` finds no problems. `index.md` built from the pages' summaries · 18 Claude Opus workers, one lecture each, briefed by Claude (Fable 5.2) · approved by: not yet
- 2026-11-27 · Fixed `tools/ingest.py`: words you can tap for their meaning were dropped from 29 course lessons. Took those pages in again · Claude (Fable 5.2) · approved by: not yet
- 2026-11-27 · Wrote the 17 questions and their marking rules (`eval/`), before any wiki page. Scored the LLM alone: 4 of 17 · Claude (Fable 5.2) · approved by: not yet
- 2026-11-27 · Took in 126 course pages and the curriculum sheet (site commit `4fd0f0d`, 101,827 words). 24 pages left out, listed in `raw/README.md` · `tools/ingest.py`, run by Claude (Fable 5.2) · approved by: not yet
- 2026-11-27 · Made the folder, the rules (`AGENTS.md`) and `tools/ingest.py` · Claude (Fable 5.2), asked by Siddhant · approved by: not yet
