import json, statistics
P = r"D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8")]
h = [r for r in R if r["kind"] == "negative" and r.get("refunded")]
print("neg refunded", len(h), "median hours_total", statistics.median(r["hours_total"] for r in h), "median hours_then", statistics.median(r["hours_then"] for r in h))
print("under 1h then", sum(1 for r in h if r["hours_then"] < 1), "under 1h total", sum(1 for r in h if r["hours_total"] < 1))
print("neg total", sum(1 for r in R if r["kind"] == "negative"), "pos total", sum(1 for r in R if r["kind"] == "positive"))
