"""The 100x brain's address: a FastMCP server over the files in this repo.

    python3 server.py                     # http://localhost:8000/mcp (MCP) and http://localhost:8000/ (plain text)
    fastmcp list server.py                # the three tools

Deployed on FastMCP Gateway (horizon.prefect.io) with entrypoint server.py:mcp. It redeploys on every push to main,
so the address always serves what is on main: this repo is the single source of truth.

Three read-only tools, the same as the old /api/brain on the course site:
    read_index()                 the index: one line per page. Read first.
    open_page(path, section?)    one page; a long page lists its sections.
    search(words)                places that share the most words with the question, rare words counting more.

The same brain as plain text, for a chat that opens a pasted link instead of connecting:
    /            the index, every page a link
    /?page=wiki/threads/schedule.md(&section=...)
    /?q=some+words
Every call is sent to PostHog as `brain_call` (tool, words or page, what came back, MCP or pasted link, the app's name; no names or IP addresses) and printed as `brain-call`. A search that finds nothing is also printed as `brain-gap`.
"""
import datetime
import json
import math
import os
import re
import subprocess
import sys
import threading
import urllib.request
from typing import Annotated
from urllib.parse import quote

from fastmcp import Context, FastMCP
from starlette.requests import Request
from starlette.responses import PlainTextResponse

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from pack import load_pages  # the same pages, cut the same way

INSTRUCTIONS = ('The 100x brain: what 100xEngineers Cohort 8 has been taught, as pages a person approved. Read the index first, '
                'open the pages you need, and answer only from pages you opened, naming the page. For dates and titles the schedule '
                'page wins. If the pages do not hold the answer, say "not known". This brain knows the course, not the person asking.')

LONG = 900   # words: a page longer than this opens as a list of its sections
HITS, SNIP = 5, 45
STOP = set("a an and are as at be by did do does for from had has have how i in is it its me my of on or our that the this to was we were what when where which who why with you your".split())


def count(s):
    return len(s.split())


def tokens(s):
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower())


# ---------- the pages, indexed once at start ----------
PAGES = {p["path"]: p for p in load_pages()}
INDEX = PAGES["index.md"]
try:
    COMMIT = subprocess.check_output(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], text=True, stderr=subprocess.DEVNULL).strip()
except Exception:
    COMMIT = ""
DOCS = []    # one per section: the unit search ranks
for p in PAGES.values():
    if p["path"] == "index.md":
        continue
    for s in p["sections"]:
        tok = tokens(p["title"] + " " + s["h"] + " " + s["text"])
        if len(tok) < 4:
            continue
        tf = {}
        for t in tok:
            tf[t] = tf.get(t, 0) + 1
        DOCS.append({"p": p, "s": s, "tf": tf, "len": len(tok)})
DF = {}
for d in DOCS:
    for t in d["tf"]:
        DF[t] = DF.get(t, 0) + 1
AVG = sum(d["len"] for d in DOCS) / (len(DOCS) or 1)


def snippet(text, q):
    flat = re.sub(r"\s+", " ", re.sub(r"\]\([^)]*\)", "]", text)).strip()
    w = flat.split(" ")
    at = next((i for i, x in enumerate(w) if any(t in x.lower() for t in q)), 0)
    start = max(0, at - 12)
    return ("… " if start else "") + " ".join(w[start:start + SNIP]) + (" …" if start + SNIP < len(w) else "")


def find(words):
    q = [t for t in dict.fromkeys(tokens(words)) if t not in STOP and t in DF]
    if not q:
        return []
    scored = []
    for d in DOCS:
        s = 0.0
        for t in q:
            f = d["tf"].get(t)
            if not f:
                continue
            idf = math.log(1 + (len(DOCS) - DF[t] + 0.5) / (DF[t] + 0.5))
            s += idf * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * d["len"] / AVG))
        if s > 0:
            scored.append((s * 1.15 if d["p"]["path"].startswith("wiki/") else s, d))   # a written page edges out its own source
    scored.sort(key=lambda x: -x[0])
    out, per = [], {}
    for _, d in scored:
        path = d["p"]["path"]
        if per.get(path, 0) >= 2:
            continue
        per[path] = per.get(path, 0) + 1
        hit = {"path": path, "page": d["p"]["title"], "section": d["s"]["h"] or "(top of page)", "words_near_the_match": snippet(d["s"]["text"], q)}
        if d["s"]["a"]:
            hit["open"] = d["s"]["a"]
        out.append(hit)
        if len(out) >= HITS:
            break
    return out


def render(sections):
    return "\n\n".join((("## " + s["h"] + "\n\n") if s["h"] else "") + s["text"] for s in sections).strip()


def norm(x):
    return re.sub(r"[^a-z0-9]+", " ", x.lower()).strip()


def open_one(path, section=""):
    """(ok, text) for one page or one section of it."""
    raw = str(path or "").strip()
    key = re.sub(r"#.*$", "", re.sub(r"^\.?/", "", raw))
    frag = raw.split("#")[1].strip() if "#" in raw else ""
    p = PAGES.get(key) or PAGES.get(key + ".md")
    if not p:
        stem = key.split("/")[-1].replace(".md", "")
        near = [k for k in PAGES if stem and stem in k][:5]
        return False, 'No page at "%s". Paths come from read_index or search, such as wiki/lectures/lecture-14.md.%s' % (
            path, (" Did you mean: " + ", ".join(near) + "?") if near else "")
    head = "Page: " + p["path"] + "\n" + (p["meta"] + "\n" if p["meta"] else "") + "\n"
    want = str(section or frag or "").strip().lower()
    if want:
        w = norm(want)
        s = (next((x for x in p["sections"] if x["a"] == want), None)
             or next((x for x in p["sections"] if norm(x["h"]) == w), None)
             or next((x for x in p["sections"] if x["h"] and w in norm(x["h"])), None))
        if not s:
            return False, head + 'No section "%s" on this page. Its sections: %s' % (section or frag, " | ".join(x["h"] for x in p["sections"] if x["h"]))
        return True, head + render([s])
    total = sum(count(s["text"]) for s in p["sections"])
    if total <= LONG:
        return True, head + render(p["sections"])
    top = p["sections"][0]["text"][:1500] + "\n\n" if p["sections"] and not p["sections"][0]["h"] else ""
    return True, (head + top + "This page is long (%d words). Its sections are listed below. Call open_page again with the same path and one of them as `section`.\n\n" % total
                  + "\n".join("- %s (%d words)" % (s["h"], count(s["text"])) for s in p["sections"] if s["h"]))


def index_text():
    return render(INDEX["sections"]) + "\n\n(%d pages%s.)" % (len(PAGES) - 1, ", commit " + COMMIT if COMMIT else "")


def gap(words):
    print("brain-gap", json.dumps({"date": datetime.date.today().isoformat(), "words": words}), flush=True)


# ---------- what people use it for: one PostHog event per call ----------
# The curriculum's PostHog project (the same public write-only key as the course site's /analytics.js), tagged
# site=100x-brain. Kept: the tool, the words or page asked for, what came back, the way in and the app's name.
# Not kept: names, IP addresses, anything that identifies a person. Off when POSTHOG_KEY is set to "off" or on localhost.
POSTHOG_KEY = os.environ.get("POSTHOG_KEY", "phc_vJczCrZxKOn9TkEV0JAZFyslqKTu8orRxfU7V9JxhiT")
POSTHOG_HOST = os.environ.get("POSTHOG_HOST", "https://us.i.posthog.com")


def _send(body):
    try:
        req = urllib.request.Request(POSTHOG_HOST + "/i/v0/e/", data=json.dumps(body).encode(), headers={"content-type": "application/json"})
        urllib.request.urlopen(req, timeout=5).read()
    except Exception as e:
        print("brain-analytics failed", type(e).__name__, flush=True)


def track(props):
    """Print the call to the server log and send it to PostHog. The answer waits at most 2 seconds for that."""
    props = {k: v for k, v in props.items() if v not in (None, "", [])}
    print("brain-call", json.dumps(props, ensure_ascii=False), flush=True)
    if POSTHOG_KEY == "off" or props.get("host", "").startswith(("localhost", "127.")):
        return
    props.update({"site": "100x-brain", "commit": COMMIT or None, "$process_person_profile": False})
    body = {"api_key": POSTHOG_KEY, "event": "brain_call", "distinct_id": "100x-brain-anon", "properties": props,
            "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    t = threading.Thread(target=_send, args=(body,), daemon=True)
    t.start()
    t.join(2)   # wait up to 2 seconds: a short answer used to go out before the event did, and the event was lost


def caller(ctx):
    """The app's own name (Claude Code, Cursor, ChatGPT...) and the host it called, as far as the request shows them."""
    out = {"via": "mcp"}
    try:
        cp = ctx.session.client_params
        info = getattr(cp, "client_info", None) or getattr(cp, "clientInfo", None)
        out["client"] = info.name + (" " + info.version if getattr(info, "version", None) else "")
    except Exception:
        pass
    try:
        from fastmcp.server.dependencies import get_http_headers
        h = get_http_headers(include_all=True)
        out["user_agent"] = (h.get("user-agent") or "")[:200]
        out["host"] = h.get("host", "")
    except Exception:
        pass
    return out


# ---------- the MCP server ----------
mcp = FastMCP("100x-brain", instructions=INSTRUCTIONS)
READ_ONLY = {"readOnlyHint": True, "openWorldHint": False}


@mcp.tool(annotations=READ_ONLY)
def read_index(ctx: Context) -> str:
    """Read this first. The index of the 100x brain: one line for every page about the 100xEngineers Cohort 8 course (each lecture, each idea, how-tos, the schedule, due dates). Then open the pages you need with open_page."""
    track(dict(caller(ctx), tool="read_index"))
    return index_text()


@mcp.tool(annotations=READ_ONLY)
def open_page(
    ctx: Context,
    path: Annotated[str, "The page path, such as wiki/threads/schedule.md or raw/lectures/lecture-14-notes.md"],
    section: Annotated[str, 'Optional. One section heading of that page, such as "04 Make rare words count more"'] = "",
) -> str:
    """Open one page of the 100x brain by its path, taken from the index or from search, such as wiki/lectures/lecture-14.md. Pages under wiki/ are short and every line names its source. Paths under raw/ are the original course pages; open one to check a line or to get more detail. A long page comes back as a list of its sections: call again with `section`."""
    ok, text = open_one(path[:300], section[:200])
    track(dict(caller(ctx), tool="open_page", path=path[:300], section=section[:200], found=ok))
    return text


@mcp.tool(annotations=READ_ONLY)
def search(ctx: Context, words: Annotated[str, 'A few specific words, such as "free tier requests per minute"']) -> str:
    """Find places in the 100x brain by words, for when the index does not point to a page. Use the few most specific words of the question (a name, a term, a number), not a whole sentence. Returns up to 5 places with the page path, the section and the words near the match. Open the page before you answer."""
    words = words[:300]
    hits = find(words)
    track(dict(caller(ctx), tool="search", words=words, found=bool(hits), hits=len(hits), top_paths=[h["path"] for h in hits[:3]]))
    if not hits:
        gap(words)
        return 'Nothing in the brain shares those words. Try fewer or different words, or read the index. If it is still not there, the answer is "not known".'
    return json.dumps(hits, indent=1, ensure_ascii=False)


# ---------- the same brain as plain text, for a pasted link ----------
LINK = re.compile(r"\]\((?:\.\./|\./)*((?:wiki|raw)/[^)\s#]+)(#[^)\s]*)?\)")


@mcp.custom_route("/", methods=["GET"])
async def readable(request: Request) -> PlainTextResponse:
    host = request.headers.get("host", request.url.netloc)
    proto = "http" if host.split(":")[0] in ("localhost", "127.0.0.1") else "https"   # the gateway does not pass the scheme on
    base = "%s://%s/" % (proto, host)

    def link(path, sec=""):
        return base + "?page=" + quote(path, safe="") + ("&section=" + quote(sec, safe="") if sec else "")

    def absolute(t):
        return LINK.sub(lambda m: "](" + link(m.group(1), (m.group(2) or "")[1:]) + ")", t)

    def text(body, status=200):
        return PlainTextResponse(body, status_code=status, headers={"cache-control": "public, max-age=300", "access-control-allow-origin": "*"})

    page, q = request.query_params.get("page"), request.query_params.get("q")
    who = {"via": "link", "user_agent": request.headers.get("user-agent", "")[:200], "host": host}
    if request.query_params.get("from"):   # a page of ours says which one it is, such as from=brain-map (the 3D map on the course site)
        who["from"] = request.query_params["from"][:40]
    if page:
        sec = request.query_params.get("section", "")[:200]
        ok, body = open_one(page[:300], sec)
        track(dict(who, tool="open_page", path=page[:300], section=sec, found=ok))
        return text(absolute(body), 200 if ok else 404)
    if q:
        hits = find(q[:300])
        track(dict(who, tool="search", words=q[:300], found=bool(hits), hits=len(hits), top_paths=[h["path"] for h in hits[:3]]))
        if not hits:
            gap(q[:300])
            return text("Nothing in the brain shares those words. Try fewer or different words, or read the index at " + base)
        return text("\n\n".join("- %s, %s\n  Open: %s\n  %s" % (h["page"], h["section"], link(h["path"], h.get("open", "")), h["words_near_the_match"]) for h in hits))
    track(dict(who, tool="read_index"))
    return text("The 100x brain: what 100xEngineers Cohort 8 has been taught, as pages a person approved.\n"
                "How to use it: read this index, open the pages you need (each link below opens one), and answer only from pages you opened, naming the page. "
                'For dates and titles the schedule page wins. If the pages do not hold the answer, say "not known".\n'
                "Search by words: " + base + "?q=your+words\n"
                "Connect a chat app or Claude Code to it as an MCP server: " + base + "mcp\n\n" + absolute(index_text()))


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
