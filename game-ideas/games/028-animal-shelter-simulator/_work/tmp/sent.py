import io, json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
rx = re.compile(sys.argv[2], re.I); want = sys.argv[3:]
R = {}
for l in io.open(sys.argv[1], encoding="utf-8"):
    d = json.loads(l); R[d["n"]] = d
for n in want:
    d = R[n]
    for key in ("text", "developer_answer"):
        t = d.get(key) or ""
        if not isinstance(t, str): t = json.dumps(t, ensure_ascii=False)
        for s in re.split(r"(?<=[.!?。！？])\s+|\n+", t):
            m = rx.search(s)
            if m:
                a = max(0, m.start() - 220); b = m.end() + 280
                print(n, "DEV" if key != "text" else "", "|", s[a:b])
