#!/usr/bin/env python3
"""Pack the brain into one file for its address (the old /api/brain on the course site; the address is now server.py).

    python3 tools/pack.py                    # writes ../100x-curriculum/api/_brain.mjs
    python3 tools/pack.py /path/to/site

The address serves exactly what is in this folder at the time of packing: index.md, every wiki page and
every source in raw/. Run it after a change is approved, then deploy the site.
"""
import datetime
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from lint import slug  # the same anchors the checker uses


def sections(body):
    """Cut a page at its headings: [{h: heading, a: anchor, text}]. Text before the first heading has h ''."""
    out, head, buf, seen = [], "", [], {}

    def flush():
        text = "\n".join(buf).strip()
        if text or head:
            a = slug(head) if head else ""
            n = seen.get(a, 0)
            seen[a] = n + 1
            out.append({"h": head, "a": a if n == 0 or not a else "%s-%d" % (a, n), "text": text})

    for line in body.split("\n"):
        m = re.match(r"^#{1,6} (.+)$", line)
        if m:
            flush()
            head, buf = m.group(1).strip(), []
        else:
            buf.append(line)
    flush()
    return out


def load_pages():
    """Every page the address serves: index.md, the wiki, then raw/. The MCP server (server.py) reads the same list."""
    files = ["index.md"] + sorted(glob.glob("wiki/*/*.md", root_dir=ROOT)) + sorted(glob.glob("raw/**/*.md", root_dir=ROOT, recursive=True))
    pages = []
    for rel in files:
        if os.path.basename(rel) == "README.md":
            continue
        text = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---\n\n?(.*)", text, re.S)
        meta, body = (m.group(1), m.group(2)) if m else ("", text)
        title = (re.search(r"^title: (.*)$", meta, re.M) or [None, rel])[1]
        pages.append({"path": rel.replace(os.sep, "/"), "title": title, "meta": meta, "sections": sections(body)})
    return pages


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    site = os.path.abspath(args[0] if args else os.path.join(ROOT, "..", "100x-curriculum"))
    pages = load_pages()
    try:
        commit = subprocess.check_output(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = ""
    brain = {"built": datetime.date.today().isoformat(), "commit": commit, "pages": pages}
    words = sum(len(s["text"].split()) for p in pages for s in p["sections"])
    dest = os.path.join(site, "api", "_brain.mjs")
    with open(dest, "w", encoding="utf-8") as f:
        f.write("/* The 100x brain, packed by tools/pack.py in the 100x-brain repo. Do not edit: change the brain, then pack again. */\n")
        f.write("export const BRAIN = " + json.dumps(brain, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("packed %d pages, %s words, into %s (%d KB)" % (len(pages), format(words, ","), dest, os.path.getsize(dest) // 1024))


if __name__ == "__main__":
    main()
