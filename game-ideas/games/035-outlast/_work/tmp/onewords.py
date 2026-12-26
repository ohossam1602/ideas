# -*- coding: utf-8 -*-
"""Strict quote test: every quoted string of 2+ words that is not word for word in the reviews,
saved pages or Steam files. No excuses for 'translated', 'guess' and the like; those are only shown."""
import json, re, sys, pathlib

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(r"D:\Omar Games\games\035-outlast")

def plain(t):
    t = t.lower().replace("\u2019", "'").replace("\u2018", "'").replace("&amp;", "&")
    t = re.sub(r"\[/?[a-z0-9=*]+\]", " ", t)
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", t)).strip()

texts = {}
for line in (ROOT / "_work" / "reviews" / "raw.jsonl").read_text("utf-8").splitlines():
    r = json.loads(line)
    texts[r.get("n") or "?"] = plain(r.get("text") or "") + " | " + plain(r.get("developer_answer") or "")
for d in ("pages", "steam"):
    for q in (ROOT / "_work" / d).rglob("*"):
        if q.is_file() and q.suffix in (".txt", ".md", ".json", ".tsv"):
            texts[q.name] = plain(q.read_text("utf-8", "replace"))
big = "\n".join(texts.values())

files = sorted(ROOT.glob("[0-1][0-9]-*.md")) + [ROOT / "images" / "index.md"]
for f in files:
    t = f.read_text("utf-8")
    seen = set()
    for ln in t.split("\n"):
        at = [i for i, ch in enumerate(ln) if ch == '"']
        spans = [(a + 1, b) for a, b in zip(at[::2], at[1::2])] if len(at) % 2 == 0 else []
        spans += [(m.start(1), m.end(1)) for m in re.finditer("\u201c([^\u201d]{2,600})\u201d", ln)]
        if len(at) % 2:
            print(f"{f.name[:2]}: odd number of quote marks: {ln[:160]}")
        for a, b in spans:
            q = ln[a:b]
            parts = [plain(x) for x in re.split(r"\s*(?:\[?\.\.\.+\]?|\[?\u2026\]?|\[[^\]]*\])\s*", q)]
            parts = [x for x in parts if len(x) > 1]
            if sum(len(x.split()) for x in parts) != 1 or q in seen:
                continue
            seen.add(q)
            pat = [r"(?<!\w)" + re.escape(x) + r"(?!\w)" for x in parts]
            if all(re.search(p, big) for p in pat):
                continue
            print(f"{f.name[:2]}: {q!r}\n      context: ...{ln[max(0, a - 90):a - 1]}[Q]{ln[b + 1:b + 60]}")
