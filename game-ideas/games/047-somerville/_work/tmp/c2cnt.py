import json, re
P = r"D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8")]
def cnt(name, pat, kind=None):
    h = [r for r in R if (kind is None or r["kind"] == kind) and re.search(pat, r["text"], re.I)]
    print(name, kind or "both", len(h))
    return h
cnt("wotw/arrival/close encounters", r"war of (the )?worlds|\barrival\b|close encounters|世界大战|世界之战|宇宙戦争|宇宙战争|войн\w+ миров|Прибытие|Krieg der Welten|guerre des mondes|guerra de los mundos|guerra dos mundos|wojna światów|우주 전쟁")
ch = r"\bchas(e|es|ed|ing)\b|pursuit|pursued|追逐|追赶|追击|追い|погон|преслед|Verfolg|poursui|persec|persegu|pości|kovala|takip|추격"
cnt("chase", ch, "negative")
cnt("chase", ch, "positive")
cnt("black bars", r"black bars?|letterbox|schwarze Balken|黑边|чёрные полос|черные полос|barras negras|bandes noires|czarne pas", "negative")
cnt("dark", r"too dark|zu dunkel|太暗|太黑|слишком темн|muy oscuro|trop sombre|za ciemn|muito escuro", "negative")
cnt("chapter3 cave/mine/tunnel", r"\b(mine|mines|cave|caves|cavern|tunnel|tunnels)\b|矿|洞穴|шахт|пещер|тоннел|туннел|Höhle|Mine\b|grotte|cueva|mina\b|caverna|jaskin|kopalni")
cnt("walk slow", r"(walk|walking|move|moves|movement|pace).{0,30}slow|slow.{0,30}(walk|walking|movement|pace|character)|走.{0,6}慢|移动.{0,4}慢|медлен|langsam|lent[oa]\b|lentement|powoln|devagar|lento", "negative")
p = r"\bmines\b|mine ?shaft|mining|(the|a|an|abandoned|that) mine\b|\bcaves?\b|cavern|\btunnels?\b|矿|洞穴|шахт|пещер|тоннел|туннел|Höhle|Bergwerk|\bMine\b.{0,30}(lang|Abschnitt)|grotte|cueva|\bminas?\b|caverna|jaskin|kopalni"
h = cnt("cave/mine strict", p)
print(sum(1 for r in h if r["kind"] == "negative"), "negative of those")
