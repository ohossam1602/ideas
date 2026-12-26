import json, re
pat = re.compile(r"boris|бори[сc]|鲍里斯|鮑里斯|鲍瑞斯|波利斯|보리스|ボリス", re.I)
n = 0; tot = 0; bad = 0
with open("reviews/raw.jsonl", encoding="utf-8") as f:
    for line in f:
        try:
            r = json.loads(line)
        except Exception:
            bad += 1; continue
        t = r.get("text", "")
        tot += 1
        if pat.search(t):
            n += 1
print("lines", tot, "with Boris", n, "bad", bad)
