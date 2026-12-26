import json, re
P = r"D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8")]
pat = r"\bdogs?\b|\bdoggo|\bpup(py)?\b|собак|пёс|пса\b|псин|狗|犬|개를|강아지|\bHund(e|es)?\b|\bperr[oi]t?o?\b|cachorr|\bc[ãa]o\b|\bchiens?\b|\bpies\b|\bpsa\b|\bpes\b|köpek|หมา|chó|hond\b|hunden|\bcane\b"
neg = [r for r in R if r["n"].startswith("N") and re.search(pat, r["text"], re.I)]
pos = [r for r in R if r["n"].startswith("P") and re.search(pat, r["text"], re.I)]
print("negative mentioning dog:", len(neg), "positive:", len(pos))
print(" ".join(r["n"] for r in neg))
