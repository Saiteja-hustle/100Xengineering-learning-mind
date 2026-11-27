#!/usr/bin/env python3
"""Check the wiki against the rules in AGENTS.md. Rules only, no model.

    python3 tools/lint.py                    # check every wiki page, then rebuild index.md
    python3 tools/lint.py wiki/concepts/x.md # check some pages only (the index is left alone)

For every wiki page it checks:
  - the top of the page has title, summary, updated (a date), written_by and approved_by
  - every paragraph and every list line links to a source in raw/
  - every linked source file exists, and so does the section the link points to
  - words inside "quotes" really appear in a linked source
  - every number on a line appears in a linked source
  - links to other wiki pages work
  - the page is 600 words or fewer
Then index.md is rebuilt: one line per page, from each page's own summary, under 200 lines.
"""
import datetime
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDERS = [("lectures", "Lectures"), ("concepts", "Ideas"), ("threads", "Across lectures"),
           ("how-to", "How to"), ("course", "From sand to language models")]
MAX_WORDS, MAX_INDEX = 600, 200
SUMMARISED = ("lectures", "threads")   # idea, how-to and course pages are listed by title only
NEED = ["title", "summary", "updated", "written_by", "approved_by"]
_cache = {}


def slug(heading):
    s = re.sub(r"[*_`]|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", heading.strip().lower())
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def norm(s):
    s = s.lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*_`>|#]", "", s)
    return re.sub(r"\s+", " ", s)


def source(path):
    """Text of a raw file, and the set of anchors its headings make."""
    if path not in _cache:
        text = open(path, encoding="utf-8").read()
        anchors, seen = set(), {}
        for h in re.findall(r"^#{1,6} (.+)$", text, re.M):
            a = slug(h)
            n = seen.get(a, 0)
            seen[a] = n + 1
            anchors.add(a if n == 0 else "%s-%d" % (a, n))
        _cache[path] = (norm(text), anchors)
    return _cache[path]


def front(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2)


def check_page(page):
    errors = []
    rel = os.path.relpath(page, ROOT)
    here = os.path.dirname(page)
    text = open(page, encoding="utf-8").read()
    meta, body = front(text)
    for k in NEED:
        if k not in meta or (k != "approved_by" and not meta[k]):
            errors.append("top of page: `%s` is missing" % k)
    if meta.get("updated") and not re.fullmatch(r"\d{4}-\d\d-\d\d", meta["updated"]):
        errors.append("top of page: `updated` must be a date like 2026-11-27")
    if "—" in text:
        errors.append("an em dash; use a comma or a full stop")
    words = len(re.sub(r"\]\([^)]*\)", "]", body).split())
    if words > MAX_WORDS:
        errors.append("%d words; the limit is %d. Split the page or cut" % (words, MAX_WORDS))
    in_code = False
    for n, line in enumerate(body.split("\n"), text[:len(text) - len(body)].count("\n") + 1):
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s or s.startswith("#") or s.startswith("See also") or re.fullmatch(r"\|[\s:|-]+\|", s):
            continue
        links = re.findall(r"\]\(([^)\s]+)\)", s)
        raw, texts = [], []
        for href in links:
            if re.match(r"https?:", href):
                continue
            path, _, anchor = href.partition("#")
            full = os.path.normpath(os.path.join(here, path))
            if not os.path.exists(full):
                errors.append("line %d: the link `%s` goes nowhere" % (n, href))
                continue
            if os.sep + "raw" + os.sep in full:
                src_text, anchors = source(full)
                raw.append(full)
                texts.append(src_text)
                if anchor and anchor not in anchors:
                    errors.append("line %d: `%s` has no section `#%s`" % (n, os.path.relpath(full, ROOT), anchor))
        if not raw:
            errors.append("line %d: no source. Every line that states a fact links to a file in raw/" % n)
            continue
        plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", "", s)      # the claim, without its source labels
        for q in re.findall(r'["“]([^"”]{12,})["”]', plain):
            if len(q.split()) >= 3 and not any(norm(q).strip(" .,!?") in t for t in texts):
                errors.append('line %d: the quoted words "%s" are not in the linked source' % (n, q[:70]))
        for num in set(re.findall(r"(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w])", re.sub(r"^\d+\.\s", "", plain))):
            bare = num.rstrip(",")
            if not any(re.search(r"(?<![\d.])%s(?![\d])" % re.escape(bare), t) for t in texts):
                errors.append("line %d: the number %s is not in the linked source" % (n, bare))
    return rel, meta, errors


def build_index(pages):
    lines = ["# Index", "", "One line per wiki page. Read this first, then open only the pages you need.",
             "For a date or a lecture title, open `wiki/threads/schedule.md`. For a due date, open `wiki/threads/due-dates.md`.", ""]
    for folder, label in FOLDERS:
        mine = sorted((rel, meta) for rel, meta in pages if rel.split(os.sep)[1] == folder)
        if not mine:
            continue
        lines += ["## " + label, ""]
        for rel, meta in mine:
            line = "- [%s](%s)" % (meta.get("title", rel), rel.replace(os.sep, "/"))
            # the index is read on every question, so only the pages that need a summary get one
            lines.append(line + (": " + meta.get("summary", "") if folder in SUMMARISED else ""))
        lines.append("")
    out = "\n".join(lines).rstrip() + "\n"
    with open(os.path.join(ROOT, "index.md"), "w", encoding="utf-8") as f:
        f.write(out)
    return out.count("\n")


def main():
    args = [os.path.abspath(a) for a in sys.argv[1:]]
    everything = not args
    pages = args or sorted(p for p in glob.glob(os.path.join(ROOT, "wiki", "*", "*.md"))
                           if os.path.basename(p) != "README.md")
    bad, seen = 0, []
    for p in pages:
        rel, meta, errors = check_page(p)
        seen.append((rel, meta))
        if errors:
            bad += 1
            print(rel)
            for e in errors:
                print("  " + e)
    if everything:
        n = build_index(seen)
        if n > MAX_INDEX:
            bad += 1
            print("index.md is %d lines; the limit is %d" % (n, MAX_INDEX))
        print("index.md rebuilt: %d pages, %d lines" % (len(seen), n))
    print("%d pages checked on %s, %d with problems" % (len(pages), datetime.date.today(), bad))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
