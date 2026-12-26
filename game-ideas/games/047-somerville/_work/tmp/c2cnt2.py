import json, re
P = r"D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8")]
pat = r"\binside\b.{0,0}|limbo|play ?dead|지옥|림보|인사이드"
pat = r"limbo|play ?dead|\bINSIDE\b|\bInside\b|\binside (and|&|or|by|game)\b|(like|than|as|and|of) inside\b|림보|인사이드|林波|地狱边境|Лимбо|Инсайд"
for k in ("negative", "positive"):
    h = [r for r in R if r["kind"] == k and re.search(pat, r["text"])]
    print(k, len(h))
