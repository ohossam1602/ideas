import json, re, sys
P = r"D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8")]
for r in R:
    if r["date"].startswith("2024-12") and re.search(r"mouse|鼠|мыш|souris|Maus|rat[oó]n|klawiat|keyboard|键盘|клавиат|WASD", r["text"], re.I):
        t = " ".join(r["text"].split())
        m = re.search(r"mouse|鼠|мыш|souris|Maus|rat[oó]n|keyboard|键盘|клавиат|WASD", t, re.I)
        print(r["n"], r["date"], r["language"], r["kind"], "...", t[max(0, m.start()-250):m.start()+350])
