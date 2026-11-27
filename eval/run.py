#!/usr/bin/env python3
"""Ask the 17 questions three ways and mark the answers with rules.

    python3 eval/run.py alone      the LLM on its own
    python3 eval/run.py search     the LLM with the three passages closest in meaning (eval/passages.json)
    python3 eval/run.py brain      the LLM with the brain's three tools, called at its address
    python3 eval/run.py table      rewrite eval/scores.md from the saved runs, without calling the LLM

Same LLM every time: Claude, through Claude Code (`claude -p`, so it runs on a Claude subscription and needs no
key). Each question gets a fresh session with no built-in tools, no memory, no project files and a one-line system
prompt. Each question is asked RUNS times (3 unless you set RUNS) and counts as right when most runs are right.
Set MODEL to choose the Claude model (default: sonnet). The brain's address: BRAIN_URL, or the public one.
"""
import datetime
import json
import concurrent.futures
import os
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score import mark

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.environ.get("MODEL", "sonnet")
SYSTEM = "Answer the question you are given."
WORKERS = int(os.environ.get("WORKERS", "5"))
EMPTY = tempfile.mkdtemp(prefix="brain-eval-")   # sessions start in an empty folder
BRAIN = os.environ.get("BRAIN_URL", "https://100x-curriculum.vercel.app/api/brain")
RUNS, ROUNDS = int(os.environ.get("RUNS", "3")), 8
TODAY = "Today is Fri 27 Nov 2026."
ASK = "Question about the 100xEngineers Cohort 8 course: "
SHORT = "Answer in a few short sentences."
PROMPT = {
    "alone": TODAY + "\n\n" + ASK + "{q}\n\n" + SHORT + " If you do not know, reply exactly: NOT KNOWN",
    "search": TODAY + "\n\nPassages found by search in the course pages:\n\n{passages}\n\n" + ASK + "{q}\n\n" + SHORT
              + " Answer only from the passages. If they do not hold the answer, reply exactly: NOT KNOWN",
    "brain": TODAY + "\n\n" + ASK + "{q}\n\nLook it up with the tools: read the index first, then open the pages you need. "
             + SHORT + " Answer only from pages you opened, and name the page. If the pages do not hold the answer, "
             "reply exactly: NOT KNOWN",
}
LABEL = {"alone": "LLM alone", "search": "Search: top 3 passages", "brain": "The brain: index, pages, search"}


def claude(prompt, with_brain):
    """One fresh Claude Code session: no built-in tools, no memory, no project files, a one-line system prompt.
    With the brain, it also gets the brain's address and may call its three tools. Returns (answer, calls, tokens, model)."""
    cmd = ["claude", "-p", prompt, "--model", MODEL, "--tools", "", "--system-prompt", SYSTEM, "--strict-mcp-config",
           "--no-session-persistence", "--setting-sources", "", "--output-format", "stream-json", "--verbose"]
    if with_brain:
        cmd += ["--mcp-config", json.dumps({"mcpServers": {"100x-brain": {"type": "http", "url": BRAIN}}}),
                "--allowedTools", ",".join("mcp__100x-brain__" + t for t in ("read_index", "open_page", "search"))]
    last = ""
    for attempt in range(3):
        try:
            out = subprocess.run(cmd, cwd=EMPTY, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=600)
        except subprocess.TimeoutExpired:
            last = "timed out"
            continue
        answer, calls, tokens, model = None, [], 0, ""
        for line in out.stdout.split("\n"):
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("type") == "assistant":
                for c in e.get("message", {}).get("content", []):
                    if c.get("type") == "tool_use":
                        calls.append({"tool": c.get("name", "").replace("mcp__100x-brain__", ""), "arguments": c.get("input")})
            elif e.get("type") == "result":
                if e.get("is_error"):
                    last = str(e.get("result"))[:300]
                    continue
                answer = e.get("result") or ""
                u = e.get("usage", {})
                tokens = sum(u.get(k, 0) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))
                model = ", ".join(e.get("modelUsage", {}).keys())
        if answer is not None:
            return answer, calls, tokens, model
        last = last or (out.stderr or out.stdout)[-300:]
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(last)


def ask(arm, q, passages):
    text = PROMPT[arm].format(q=q["q"], passages="\n\n".join(
        "[%d] %s\n%s" % (n + 1, p["id"], p["text"]) for n, p in enumerate(passages.get(q["id"], []))))
    return claude(text, arm == "brain")


def run(arm):
    questions = json.load(open(os.path.join(HERE, "questions.json"), encoding="utf-8"))
    passages = json.load(open(os.path.join(HERE, "passages.json"), encoding="utf-8"))["top3"] if arm == "search" else {}
    path = os.path.join(HERE, "runs", arm + ".json")
    os.makedirs(os.path.join(HERE, "runs"), exist_ok=True)

    def one(q):
        runs = []
        for _ in range(RUNS):
            try:
                answer, calls, used, model = ask(arm, q, passages)
            except RuntimeError as e:
                answer, calls, used, model = "ERROR: %s" % e, [], 0, ""
            runs.append({"answer": answer, "right": mark(q, answer), "calls": calls, "tokens": used, "model": model})
        right = sum(r["right"] for r in runs) * 2 > RUNS
        sys.stderr.write("%s %s  %s\n" % ("✓" if right else "✗", q["id"], runs[0]["answer"].replace("\n", " ")[:110]))
        return {"id": q["id"], "group": q["group"], "q": q["q"], "want": q["want"], "right": right, "runs": runs}

    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        rows = list(pool.map(one, questions))
    models = sorted({r["model"] for row in rows for r in row["runs"] if r["model"]})
    out = {"arm": arm, "date": datetime.date.today().isoformat(), "model": ", ".join(models) or MODEL, "runs_per_question": RUNS,
           "address": BRAIN if arm == "brain" else None, "score": sum(r["right"] for r in rows), "of": len(rows),
           "errors": sum(1 for row in rows for r in row["runs"] if r["answer"].startswith("ERROR")), "rows": rows}
    json.dump(out, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("%s: %d of %d (%d errors)" % (arm, out["score"], out["of"], out["errors"]))
    table()


def table():
    arms = {}
    for arm in ("alone", "search", "brain"):
        p = os.path.join(HERE, "runs", arm + ".json")
        if os.path.exists(p):
            arms[arm] = json.load(open(p, encoding="utf-8"))
            if "claude" not in arms[arm].get("model", ""):   # a run from before the eval moved to Claude
                del arms[arm]
                continue
            by_id = {q["id"]: q for q in json.load(open(os.path.join(HERE, "questions.json"), encoding="utf-8"))}
            for row in arms[arm]["rows"]:      # mark the saved answers again, so the table always follows score.py
                for r in row["runs"]:
                    r["right"] = mark(by_id[row["id"]], r["answer"])
                row["right"] = sum(r["right"] for r in row["runs"]) * 2 > len(row["runs"])
            arms[arm]["score"] = sum(row["right"] for row in arms[arm]["rows"])
            json.dump(arms[arm], open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    if not arms:
        return
    questions = json.load(open(os.path.join(HERE, "questions.json"), encoding="utf-8"))
    groups = []
    for q in questions:
        if q["group"] not in groups:
            groups.append(q["group"])
    names = {"bench": "From the Lecture 16 bench", "across": "Across lectures", "stale": "Stale or conflicting", "not known": "Must say not known"}
    L = ["# Scores", "",
         "The same 17 questions, the same LLM (`%s`), three ways. Marked by rules in `score.py`, never by an LLM." % next(iter(arms.values()))["model"],
         "A question counts when most of its runs are right; the question table shows right runs out of runs asked. `run.py` writes this file.", "",
         "| | " + " | ".join(LABEL[a] for a in arms) + " |", "| --- |" + " --- |" * len(arms)]
    for g in groups:
        ids = [q["id"] for q in questions if q["group"] == g]
        cells = []
        for a in arms:
            got = sum(1 for r in arms[a]["rows"] if r["id"] in ids and r["right"])
            cells.append("%d of %d" % (got, len(ids)))
        L.append("| %s | %s |" % (names.get(g, g), " | ".join(cells)))
    L.append("| **All** | " + " | ".join("**%d of %d**" % (arms[a]["score"], arms[a]["of"]) for a in arms) + " |")
    L.append("| Run on | " + " | ".join(arms[a]["date"] for a in arms) + " |")
    L.append("| Times each question was asked | " + " | ".join(str(arms[a]["runs_per_question"]) for a in arms) + " |")
    L += ["", "## Question by question", "", "| | Question | Known answer | " + " | ".join(LABEL[a] for a in arms) + " |",
          "| --- | --- | --- |" + " --- |" * len(arms)]
    for q in questions:
        cells = []
        for a in arms:
            r = next(r for r in arms[a]["rows"] if r["id"] == q["id"])
            n = sum(x["right"] for x in r["runs"])
            cells.append(("right" if r["right"] else "wrong") + " (%d/%d)" % (n, len(r["runs"])))
        L.append("| %s | %s | %s | %s |" % (q["id"], q["q"].replace("|", "/"), q["want"].replace("|", "/"), " | ".join(cells)))
    L += ["", "Every answer the LLM gave is in `runs/`, with the pages it opened.", ""]
    open(os.path.join(HERE, "scores.md"), "w", encoding="utf-8").write("\n".join(L))


if __name__ == "__main__":
    arm = sys.argv[1] if len(sys.argv) > 1 else ""
    if arm == "table":
        table()
    elif arm in PROMPT:
        run(arm)
    else:
        sys.exit(__doc__)
