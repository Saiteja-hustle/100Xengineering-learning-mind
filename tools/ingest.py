#!/usr/bin/env python3
"""Copy the published course pages into raw/ as plain markdown.

    python3 tools/ingest.py                 # site repo at ../100x-curriculum
    python3 tools/ingest.py /path/to/site   # somewhere else
    python3 tools/ingest.py --no-sheet      # skip the curriculum sheet

A page is taken in when all four are true:
  1. it is published (committed in the site repo),
  2. the curriculum map links to it, directly or through another page,
  3. its lecture has been taught,
  4. it has prose to read (40 words or more once menus are removed).

Every other page is listed in raw/README.md with the reason it was left out.
This script is the only thing that writes in raw/. It changes a file only when
the page itself changed, so a second run on the same site changes nothing.
"""
import csv
import datetime
import io
import json
import os
import re
import subprocess
import sys
import urllib.request

from bs4 import BeautifulSoup, NavigableString, Tag

SITE = "https://100x-curriculum.vercel.app"
PILE = ("c8/", "harness-engineering-2/")           # where course pages live
MAP_SEEDS = ("c8-module2-map.html", "guides.js")   # where the map keeps its links
MIN_WORDS = 40
# Pages held back until their lecture is taught. Remove a line to take them in.
HOLD = {
    "c8/module-2/lecture-16-": "held until Lecture 16 is taught (Sat 28 Nov 2026)",
    "c8/module-2/lecture-15-": "held until Lecture 15 is taught (Fri 27 Nov 2026)",
    "harness-engineering-2/": "held until Lecture 16 is taught (Sat 28 Nov 2026): it uses the name Lecture 16 derives",
}
# Parts of a page that are cut before it is saved, with the reason.
CUT = {
    "c8/module-2/hackathon/index.html": [("#winners", "names learners")],
}
SHEET_ID = "1Kg6T-dJWaYx_JCPiRk3u0nBuAQcsCVRDPj1NFKP4WzM"
SHEET_TABS = {"no-code-track": "", "code-track": "368290478"}
SHEET_KEEP = ["Type", "Tools", "Arc", "Students can", "Done Equals / milestone",
              "Status", "Learning Outcomes"]      # prep notes and owner are left out

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "raw")
TODAY = datetime.date.today().isoformat()


# ---------- the site repo ----------

def git(site, *args):
    return subprocess.check_output(["git", "-C", site, *args], text=True)


def published(site):
    return [f for f in git(site, "ls-files").split("\n") if f]


def read(site, path):
    return git(site, "show", "HEAD:" + path)


def page_url(path):
    p = re.sub(r"\.html$", "", path)
    p = re.sub(r"(^|/)index$", r"\1", p)
    return SITE + "/" + p


def make_resolver(site, files):
    html = {f for f in files if f.endswith(".html")}
    redirects = {}
    try:
        for r in json.loads(read(site, "vercel.json")).get("redirects", []):
            if ":" not in r["source"] and ":" not in r["destination"]:
                redirects[r["source"].rstrip("/")] = r["destination"]
    except Exception:
        pass

    def resolve(base, href):
        href = href.split("#")[0].split("?")[0]
        if href.startswith(SITE):
            href = href[len(SITE):] or "/"
        if not href or re.match(r"^[a-z]+:", href):
            return None
        if not href.startswith("/"):
            href = os.path.join("/" + os.path.dirname(base), href)
        p = os.path.normpath(href).rstrip("/")
        p = redirects.get(p, p).rstrip("/").lstrip("/")
        for cand in (p, p + ".html", p + "/index.html"):
            if cand in html:
                return cand
        return None

    return resolve


def linked_from_map(site, files, resolve):
    """Every page you can reach by clicking, starting at the curriculum map."""
    queue, seen = [], set()
    for seed in MAP_SEEDS:
        if seed not in files:
            continue
        text = read(site, seed)
        if seed.endswith(".html"):
            queue.append(seed)
        for h in re.findall(r"""["'`](/?(?:c8|harness-engineering-2)/[^"'`\s]*)["'`]""", text):
            r = resolve("x.html", "/" + h.lstrip("/"))
            if r:
                queue.append(r)
    while queue:
        f = queue.pop()
        if f in seen:
            continue
        seen.add(f)
        for h in re.findall(r'href="([^"]+)"', read(site, f)):
            r = resolve(f, h)
            if r and r not in seen:
                queue.append(r)
    return seen


# ---------- HTML to markdown ----------

DROP = {"script", "style", "noscript", "template", "nav", "button", "footer", "aside",
        "form", "input", "select", "textarea", "canvas", "iframe", "video", "audio",
        "head", "dialog"}
BLOCKS = {"p", "div", "section", "article", "main", "header", "ul", "ol", "pre",
          "blockquote", "table", "dl", "figure", "details", "hr", "h1", "h2", "h3",
          "h4", "h5", "h6", "svg", "figcaption", "summary", "li", "dt", "dd"}


def squash(s):
    return re.sub(r"\s+", " ", s)


class Page:
    def __init__(self, path, resolve):
        self.path, self.resolve = path, resolve

    def link(self, href):
        if not href or href.startswith("#"):
            return None
        if re.match(r"^(https?:|mailto:)", href):
            return href
        target = self.resolve(self.path, href)
        if not target:
            return None
        frag = "#" + href.split("#")[1] if "#" in href else ""
        return page_url(target) + frag

    def inline(self, el):
        out = []
        for c in el.children:
            if isinstance(c, NavigableString):
                if type(c) is NavigableString:
                    out.append(squash(str(c)))
                continue
            if not isinstance(c, Tag) or c.name == "svg":
                continue
            # a word you can tap for its meaning is still a word of the sentence
            term = c.name == "button" and (c.has_attr("data-term") or c.has_attr("data-def"))
            if c.name in DROP and not term:
                continue
            t = self.inline(c).strip()
            if c.name == "br":
                out.append(" ")
            elif not t:
                continue
            elif c.name in ("b", "strong"):
                out.append("**" + t + "**")
            elif c.name in ("i", "em"):
                out.append("*" + t + "*")
            elif c.name in ("code", "kbd", "samp"):
                out.append("`" + squash(c.get_text()).strip() + "`")
            elif c.name == "a":
                url = self.link(c.get("href", ""))
                out.append("[" + t + "](" + url + ")" if url else t)
            else:
                # a number chip glued to its heading ("04Make ...") needs a space
                out.append(t + " " if c.name == "span" and "n" in c.get("class", []) else t)
        text = squash("".join(out))
        return re.sub(r"\s+([,.;:!?])", r"\1", text)

    def has_block(self, el):
        return any(isinstance(c, Tag) and c.name in BLOCKS for c in el.children)

    def blocks(self, el, out):
        run = []

        def flush():
            fake = BeautifulSoup("<span></span>", "html.parser").span
            for n in run:
                fake.append(n.__copy__() if isinstance(n, Tag) else NavigableString(str(n)))
            text = self.inline(fake).strip()
            if text:
                out.append(text)
            run.clear()

        for c in list(el.children):
            if isinstance(c, NavigableString):
                if type(c) is NavigableString:
                    run.append(c)
                continue
            term = c.name == "button" and (c.has_attr("data-term") or c.has_attr("data-def"))
            if (c.name in DROP and not term) or c.get("hidden") is not None:
                continue
            if c.name not in BLOCKS:
                run.append(c)
                continue
            flush()
            self.block(c, out)
        flush()

    def block(self, c, out):
        n, cls = c.name, c.get("class", [])
        if n == "details" and "mtoc" in cls:
            return
        if re.fullmatch(r"h[1-6]", n):
            t = self.inline(c).strip()
            if t:
                out.append("#" * int(n[1]) + " " + t)
        elif n == "p":
            t = self.inline(c).strip()
            if t:
                out.append("> " + t if "pull" in cls else t)
        elif n in ("ul", "ol"):
            out.append("\n".join(self.items(c, 0)))
        elif n == "pre":
            out.append("```\n" + c.get_text().strip("\n") + "\n```")
        elif n == "blockquote":
            inner = []
            self.blocks(c, inner)
            out.append("\n>\n".join("> " + x.replace("\n", "\n> ") for x in inner))
        elif n == "table":
            out.append(self.table(c))
        elif n == "dl":
            lines, term = [], None
            for x in c.find_all(["dt", "dd"]):
                if x.name == "dt":
                    term = self.inline(x).strip()
                else:
                    lines.append("- **" + (term or "") + "**: " + self.inline(x).strip())
            out.append("\n".join(lines))
        elif n == "figure":
            self.figure(c, out)
        elif n == "svg":
            label = c.get("aria-label")
            if label:
                out.append("> Sketch: " + squash(label).strip())
        elif n == "details":
            s = c.find("summary")
            if s:
                out.append("**" + self.inline(s).strip() + "**")
                s.extract()
            self.blocks(c, out)
        elif n == "hr":
            out.append("---")
        elif self.has_block(c):
            self.blocks(c, out)
        else:
            t = self.inline(c).strip()
            if t:
                out.append(t)

    def items(self, lst, depth):
        lines, i = [], 0
        for li in lst.find_all("li", recursive=False):
            i += 1
            mark = "%d." % i if lst.name == "ol" else "-"
            subs = [s.extract() for s in li.find_all(["ul", "ol"], recursive=False)]
            inner = []
            self.blocks(li, inner)
            text = " ".join(x.replace("\n", " ") for x in inner if not x.startswith("```"))
            code = [x for x in inner if x.startswith("```")]
            lines.append("    " * depth + mark + " " + text)
            for x in code:
                lines.append("\n".join("    " * (depth + 1) + l for l in x.split("\n")))
            for s in subs:
                lines.extend(self.items(s, depth + 1))
        return lines

    def table(self, t):
        rows = []
        for tr in t.find_all("tr"):
            cells = [self.inline(x).strip().replace("|", "\\|") or " "
                     for x in tr.find_all(["th", "td"], recursive=False)]
            if cells:
                rows.append(cells)
        if not rows:
            return ""
        width = max(len(r) for r in rows)
        rows = [r + [" "] * (width - len(r)) for r in rows]
        lines = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * width]
        lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        return "\n".join(lines)

    def figure(self, f, out):
        lines = []
        for svg in f.find_all("svg"):
            if svg.get("aria-label"):
                lines.append("> Sketch: " + squash(svg["aria-label"]).strip())
            svg.extract()
        for img in f.find_all("img"):
            if img.get("alt"):
                lines.append("> Picture: " + squash(img["alt"]).strip())
        cap = f.find("figcaption")
        if cap:
            t = self.inline(cap).strip()
            if t:
                lines.append("> Caption: " + t)
            cap.extract()
        if lines:
            out.append("\n>\n".join(lines))
        rest = []
        self.blocks(f, rest)       # a figure can also hold a table or code
        out.extend(rest)


def convert(html, path, resolve):
    soup = BeautifulSoup(html, "html.parser")
    for selector, _ in CUT.get(path, []):
        for el in soup.select(selector):
            el.decompose()
    title = squash(soup.title.get_text()).strip() if soup.title else ""
    title = re.sub(r"\s*\|\s*100xEngineers$", "", title)
    main = soup.find("main") or soup.body or soup
    kick = main.find(class_="fp-where") or main.find("p", class_="kick")
    about = squash(kick.get_text(" ")).strip() if kick else ""
    if kick:
        kick.extract()
    out = []
    Page(path, resolve).blocks(main, out)
    body = "\n\n".join(x for x in out if x.strip())
    body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"
    return title, about, body


# ---------- where each page goes ----------

def destination(path):
    m = re.match(r"c8/module-2/first-principles/(.*)\.html$", path)
    if m:
        return "course/" + m.group(1) + ".md"
    m = re.match(r"c8/module-2/lecture-(\d\d)-[^/]+/(.*)\.html$", path)
    if m:
        num, rest = m.group(1), m.group(2).split("/")
        name = rest[-1]
        if name == "index":
            name = rest[-2] if len(rest) > 1 else "overview"
        folder = "practice" if name in ("practice-set", "office-hour") else "lectures"
        return "%s/lecture-%s-%s.md" % (folder, num, name)
    m = re.match(r"c8/module-2/([^/]+)/(.*)\.html$", path)
    if m:
        name = m.group(1) if m.group(2) == "index" else m.group(1) + "-" + m.group(2).replace("/", "-")
        return "practice/" + name + ".md"
    m = re.match(r"c8/([^/]+)\.html$", path)            # the first code-track pages
    if m:
        return "lectures/code-track-" + ("pages" if m.group(1) == "index" else m.group(1)) + ".md"
    m = re.match(r"(?:c8/)?(.*)\.html$", path)
    name = re.sub(r"(^|/)index$", "", m.group(1)).replace("/", "-")
    return "practice/" + name + ".md"


def lecture_of(path, about):
    m = re.search(r"lecture-(\d\d)-", path) or re.search(r"Lecture (\d+)", about)
    return str(int(m.group(1))) if m else ""


# ---------- writing ----------

def split_front(text):
    m = re.match(r"---\n(.*?)\n---\n\n?(.*)", text, re.S)
    return (m.group(1), m.group(2)) if m else ("", text)


def write_if_changed(rel, front, body):
    """Returns 'new', 'changed' or 'same'. An unchanged page keeps its old date."""
    dest = os.path.join(RAW, rel)
    state = "new"
    if os.path.exists(dest):
        _, old_body = split_front(open(dest, encoding="utf-8").read())
        if old_body == body:
            return "same"
        state = "changed"
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    head = "\n".join("%s: %s" % (k, v) for k, v in front if v != "")
    with open(dest, "w", encoding="utf-8") as f:
        f.write("---\n" + head + "\n---\n\n" + body)
    return state


def ingest_pages(site):
    files = published(site)
    resolve = make_resolver(site, files)
    linked = linked_from_map(site, files, resolve)
    commit = git(site, "rev-parse", "--short", "HEAD").strip()
    pages = sorted(f for f in files if f.endswith(".html") and f.startswith(PILE))
    taken, left, states = [], [], {"new": [], "changed": [], "same": []}
    for path in pages:
        hold = next((why for pre, why in HOLD.items() if path.startswith(pre)), None)
        if "/_plan/" in path:
            left.append((path, "a working file, not a course page"))
            continue
        if path not in linked:
            left.append((path, "published, but the curriculum map does not link to it"))
            continue
        if hold:
            left.append((path, hold))
            continue
        title, about, body = convert(read(site, path), path, resolve)
        words = len(body.split())
        if words < MIN_WORDS:
            left.append((path, "an interactive page with almost no prose (%d words)" % words))
            continue
        rel = destination(path)
        front = [("title", title), ("page", page_url(path)), ("file", path),
                 ("lecture", lecture_of(path, about)), ("about", about),
                 ("taken", TODAY), ("site_commit", commit), ("words", words)]
        states[write_if_changed(rel, front, body)].append(rel)
        taken.append((rel, title, page_url(path), words))
    assert len(taken) + len(left) == len(pages), "a page was neither taken nor left out"
    assert len({t[0] for t in taken}) == len(taken), "two pages want the same file name"
    return pages, taken, left, states, commit


def ingest_sheet():
    done = []
    for name, gid in SHEET_TABS.items():
        url = "https://docs.google.com/spreadsheets/d/%s/gviz/tq?tqx=out:csv&headers=0" % SHEET_ID
        if gid:
            url += "&gid=" + gid
        text = urllib.request.urlopen(url, timeout=30).read().decode("utf-8")
        rows = list(csv.reader(io.StringIO(text)))
        head = next(i for i, r in enumerate(rows) if len(r) > 1 and r[1].strip() == "Lecture title")
        cols = [c.strip() for c in rows[head]]
        out = ["# Curriculum sheet: " + name.replace("-", " "), "",
               "One section per row of the sheet. The sheet is the authority for dates and titles.", ""]
        for r in rows[head + 1:]:
            if not any(x.strip() for x in r):
                continue
            out.append("## " + " · ".join(x for x in (r[0].strip(), squash(r[1]).strip()) if x))
            out.append("")
            for col in SHEET_KEEP:
                if col in cols and r[cols.index(col)].strip():
                    val = r[cols.index(col)].strip()
                    label = "Done equals" if col.startswith("Done") else col.capitalize()
                    if "\n" in val:
                        out.append("- %s:" % label)
                        out += ["    - " + squash(re.sub(r"^[•\d.\s⁠]+", "", l)).strip()
                                for l in val.split("\n") if l.strip()]
                    else:
                        out.append("- %s: %s" % (label, squash(val)))
            out.append("")
        body = "\n".join(out).strip() + "\n"
        rel = "sheet/%s.md" % name
        sheet_url = "https://docs.google.com/spreadsheets/d/%s/" % SHEET_ID
        front = [("title", "Curriculum sheet, " + name.replace("-", " ")), ("page", sheet_url),
                 ("taken", TODAY), ("words", len(body.split()))]
        done.append((rel, front[0][1], sheet_url, len(body.split()), write_if_changed(rel, front, body)))
    return done


def write_manifest(pages, taken, left, sheet, commit):
    total = sum(t[3] for t in taken) + sum(s[3] for s in sheet)
    folders = {}
    for rel, _, _, words in taken + [s[:4] for s in sheet]:
        f = rel.split("/")[0]
        n, w = folders.get(f, (0, 0))
        folders[f] = (n + 1, w + words)
    L = ["# raw/: the sources", "",
         "Written by `tools/ingest.py`. Nobody edits these files, not a model and not a person.",
         "When a page changes on the site, the script replaces its copy here and git keeps the old one.",
         "", "Site commit `%s`. The site has %d published pages. %d are in, %d are left out."
         % (commit, len(pages), len(taken), len(left)),
         "With the sheet that is %d files and %s words." % (len(taken) + len(sheet), format(total, ",")),
         "", "| Folder | Files | Words |", "| --- | --- | --- |"]
    for f in sorted(folders):
        L.append("| `%s/` | %d | %s |" % (f, folders[f][0], format(folders[f][1], ",")))
    L += ["", "## What is in", "", "| File | Page | Words |", "| --- | --- | --- |"]
    for rel, title, url, words in sorted(taken) + [s[:4] for s in sheet]:
        L.append("| [%s](%s) | [%s](%s) | %s |" % (rel, rel, title.replace("|", "/"), url, format(words, ",")))
    L += ["", "## What is left out, and why", "", "| Page | Why |", "| --- | --- |"]
    for path, why in sorted(left, key=lambda x: (x[1], x[0])):
        L.append("| `%s` | %s |" % (path, why))
    for path in sorted(CUT):
        for selector, why in CUT[path]:
            L.append("| `%s`, the part `%s` | %s |" % (path, selector, why))
    L += ["| Curriculum sheet: prep notes and owner columns | notes for the teaching team |",
          "| Lecture transcripts | they name learners |", ""]
    with open(os.path.join(RAW, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    return total


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    site = os.path.abspath(args[0] if args else os.path.join(ROOT, "..", "100x-curriculum"))
    pages, taken, left, states, commit = ingest_pages(site)
    sheet = [] if "--no-sheet" in sys.argv else ingest_sheet()
    if not sheet:   # keep what an earlier run took in
        for name in SHEET_TABS:
            p = os.path.join(RAW, "sheet", name + ".md")
            if os.path.exists(p):
                front, body = split_front(open(p, encoding="utf-8").read())
                sheet.append(("sheet/%s.md" % name, "Curriculum sheet, " + name.replace("-", " "),
                              "https://docs.google.com/spreadsheets/d/%s/" % SHEET_ID,
                              len(body.split()), "same"))
    total = write_manifest(pages, taken, left, sheet, commit)
    for s in sheet:
        if s[4] in states:
            states[s[4]].append(s[0])
    expected = {t[0] for t in taken} | {s[0] for s in sheet} | {"README.md"}
    stray = []
    for d, _, fs in os.walk(RAW):
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), RAW)
            if rel not in expected and not f.startswith("."):
                stray.append(rel)
    print("site commit %s: %d published pages, %d taken in, %d left out"
          % (commit, len(pages), len(taken), len(left)))
    print("raw/ now holds %d files, %s words" % (len(taken) + len(sheet), format(total, ",")))
    print("new %d, changed %d, same %d" % tuple(len(states[k]) for k in ("new", "changed", "same")))
    for rel in states["changed"]:
        print("  changed: raw/" + rel)
    for rel in sorted(stray):
        print("  not from this run (page gone from the site?): raw/" + rel)


if __name__ == "__main__":
    main()
