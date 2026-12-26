import json, re, sys

R = {}
for line in open(r"D:\Omar Games\games\014-firefighting-simulator-the-squad\_work\reviews\raw.jsonl", encoding="utf-8"):
    o = json.loads(line)
    R[o["n"]] = o


def show(n, width=420, ans=False):
    o = R.get(n)
    if not o:
        print(n, "NOT IN SAMPLE")
        return
    t = " ".join(o["text"].split())
    print(f"{n} [{o['kind'][:3]} {o['date']} then {o['hours_then']}h tot {o['hours_total']}h help {o['helpful']} {o['language']}] {t[:width]}")
    if ans and o.get("developer_answer"):
        print("   ANSWER:", " ".join(o["developer_answer"].split())[:900])


def near(n, word, span=160):
    o = R.get(n)
    if not o:
        print(n, "NOT IN SAMPLE")
        return
    t = " ".join(o["text"].split())
    hits = [m.start() for m in re.finditer(word, t, re.I)]
    if not hits:
        print(f"{n}: no match for {word!r}  (len {len(t)}) start: {t[:200]}")
        return
    for h in hits[:3]:
        print(f"{n} [{o['language']} help {o['helpful']}]: ...{t[max(0,h-span):h+span]}...")


def find(rx, kind=None, maxn=40, width=200, d0=None, d1=None):
    c = []
    for n, o in R.items():
        if kind and o["kind"] != kind:
            continue
        if d0 and o["date"] < d0:
            continue
        if d1 and o["date"] > d1:
            continue
        m = re.search(rx, o["text"], re.I)
        if m:
            c.append((n, o, m))
    print(f"== {rx!r} kind={kind} {d0 or ''}-{d1 or ''}: {len(c)} reviews")
    for n, o, m in c[:maxn]:
        t = " ".join(o["text"].split())
        h = t.lower().find(" ".join(m.group(0).split()).lower())
        if h < 0:
            h = 0
        print(f"  {n}: ...{t[max(0,h-width//2):h+width//2]}...")
    return c
