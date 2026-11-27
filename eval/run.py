#!/usr/bin/env python3
"""Ask the 17 questions three ways and mark the answers with rules.

    python3 eval/run.py alone      the model on its own
    python3 eval/run.py search     the model with the three passages closest in meaning (eval/passages.json)
    python3 eval/run.py brain      the model with the brain's three tools, called at its address
    python3 eval/run.py table      rewrite eval/scores.md from the saved runs, without calling the model

Same model every time: openai/gpt-oss-120b on Groq, no system prompt, no settings. Each question is asked
RUNS times (3, or set RUNS=1) and counts as right when most runs are right. Key: GROQ_API_KEY in the environment.
A run that stops part way picks up where it left off: delete eval/runs/<way>.json to start again.
The brain's address: BRAIN_URL, or the public one.
"""
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score import mark

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL, GROQ = "openai/gpt-oss-120b", "https://api.groq.com/openai/v1/chat/completions"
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
LABEL = {"alone": "Model alone", "search": "Search: top 3 passages", "brain": "The brain: index, pages, search"}


def post(url, body, headers, tries=10):
    data = json.dumps(body).encode()
    for attempt in range(tries):
        req = urllib.request.Request(url, data=data, headers=dict({"content-type": "application/json",
                                     "accept": "application/json", "user-agent": "brain-eval/1.0"}, **headers))
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read().decode() or "null")
        except urllib.error.HTTPError as e:
            text = e.read().decode()[:300]
            if e.code in (429, 500, 502, 503) and attempt < tries - 1:
                wait = float(e.headers.get("retry-after") or 8) + 1
                sys.stderr.write(" [%d, wait %ds]" % (e.code, wait))
                time.sleep(wait)
                continue
            raise RuntimeError("%s %s: %s" % (url, e.code, text))
        except urllib.error.URLError as e:
            if attempt < tries - 1:
                time.sleep(4)
                continue
            raise RuntimeError("%s: %s" % (url, e))


def groq(key, messages, tools=None):
    body = {"model": MODEL, "messages": messages}
    if tools:
        body["tools"] = tools
    out = post(GROQ, body, {"authorization": "Bearer " + key})
    return out["choices"][0]["message"], out.get("usage", {})


_rpc = [0]


def brain(method, params=None):
    _rpc[0] += 1
    out = post(BRAIN, {"jsonrpc": "2.0", "id": _rpc[0], "method": method, "params": params or {}}, {})
    if "error" in out:
        raise RuntimeError("brain: " + json.dumps(out["error"]))
    return out["result"]


def ask(arm, q, key, passages, tools):
    if arm == "brain":
        messages = [{"role": "user", "content": PROMPT[arm].format(q=q["q"])}]
        calls, used = [], 0
        for _ in range(ROUNDS):
            msg, usage = groq(key, messages, tools)
            used += usage.get("total_tokens", 0)
            if not msg.get("tool_calls"):
                return msg.get("content") or "", calls, used
            messages.append({"role": "assistant", "content": msg.get("content") or "", "tool_calls": msg["tool_calls"]})
            for c in msg["tool_calls"]:
                try:
                    args = json.loads(c["function"]["arguments"] or "{}")
                    res = brain("tools/call", {"name": c["function"]["name"], "arguments": args})
                    text = "\n".join(x.get("text", "") for x in res.get("content", []))
                except Exception as e:  # a bad call is shown to the model, as a real app would
                    args, text = c["function"].get("arguments"), "Error: %s" % e
                calls.append({"tool": c["function"]["name"], "arguments": args, "characters": len(text)})
                messages.append({"role": "tool", "tool_call_id": c["id"], "content": text})
        return "", calls, used
    text = PROMPT[arm].format(q=q["q"], passages="\n\n".join(
        "[%d] %s\n%s" % (i + 1, p["id"], p["text"]) for i, p in enumerate(passages.get(q["id"], []))))
    msg, usage = groq(key, [{"role": "user", "content": text}])
    return msg.get("content") or "", [], usage.get("total_tokens", 0)


def run(arm):
    key = os.environ.get("GROQ_API_KEY", "")
    if not key:
        sys.exit("Set GROQ_API_KEY first.")
    questions = json.load(open(os.path.join(HERE, "questions.json"), encoding="utf-8"))
    passages = json.load(open(os.path.join(HERE, "passages.json"), encoding="utf-8"))["top3"] if arm == "search" else {}
    tools = None
    if arm == "brain":
        brain("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "brain-eval", "version": "1.0"}})
        tools = [{"type": "function", "function": {"name": t["name"], "description": t["description"], "parameters": t["inputSchema"]}}
                 for t in brain("tools/list")["tools"]]
    path = os.path.join(HERE, "runs", arm + ".json")
    os.makedirs(os.path.join(HERE, "runs"), exist_ok=True)
    rows = []
    if os.path.exists(path):   # keep finished questions from a run that stopped part way
        old = json.load(open(path, encoding="utf-8"))
        if old.get("partial"):
            rows = [r for r in old["rows"] if not any(x["answer"].startswith("ERROR") for x in r["runs"])]
    done = {r["id"] for r in rows}

    def save(partial):
        out = {"arm": arm, "date": datetime.date.today().isoformat(), "model": MODEL, "runs_per_question": RUNS,
               "address": BRAIN if arm == "brain" else None, "score": sum(r["right"] for r in rows), "of": len(rows), "rows": rows}
        if partial:
            out["partial"] = True
        json.dump(out, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        return out

    for q in questions:
        if q["id"] in done:
            continue
        runs = []
        for _ in range(RUNS):
            try:
                answer, calls, used = ask(arm, q, key, passages, tools)
            except RuntimeError as e:
                answer, calls, used = "ERROR: %s" % e, [], 0
            runs.append({"answer": answer, "right": mark(q, answer), "calls": calls, "tokens": used})
        right = sum(r["right"] for r in runs) * 2 > RUNS
        rows.append({"id": q["id"], "group": q["group"], "q": q["q"], "want": q["want"], "right": right, "runs": runs})
        sys.stderr.write("%s %s  %s\n" % ("✓" if right else "✗", q["id"], runs[0]["answer"].replace("\n", " ")[:110]))
        save(True)
    order = [q["id"] for q in questions]
    rows.sort(key=lambda r: order.index(r["id"]))
    out = save(False)
    print("%s: %d of %d" % (arm, out["score"], out["of"]))
    table()


def table():
    arms = {}
    for arm in ("alone", "search", "brain"):
        p = os.path.join(HERE, "runs", arm + ".json")
        if os.path.exists(p):
            arms[arm] = json.load(open(p, encoding="utf-8"))
            if arms[arm].get("partial"):
                del arms[arm]
    if not arms:
        return
    questions = json.load(open(os.path.join(HERE, "questions.json"), encoding="utf-8"))
    groups = []
    for q in questions:
        if q["group"] not in groups:
            groups.append(q["group"])
    names = {"bench": "From the Lecture 16 bench", "across": "Across lectures", "stale": "Stale or conflicting", "not known": "Must say not known"}
    L = ["# Scores", "",
         "The same 17 questions, the same model (`%s`), three ways. Marked by rules in `score.py`, never by a model." % MODEL,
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
    L += ["", "Every answer the model gave is in `runs/`.", ""]
    open(os.path.join(HERE, "scores.md"), "w", encoding="utf-8").write("\n".join(L))


if __name__ == "__main__":
    arm = sys.argv[1] if len(sys.argv) > 1 else ""
    if arm == "table":
        table()
    elif arm in PROMPT:
        run(arm)
    else:
        sys.exit(__doc__)
