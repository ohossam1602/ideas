import json, re
P = r"D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8")]
def c(n, p):
    h = [r["n"] for r in R if re.search(p, r["text"], re.I)]
    print(n, len(h), h[:12])
c("bus", r"\bbus\b|автобус|巴士|公交|autobus|ônibus")
c("well/bucket", r"\bbucket|\bthe well\b|well puzzle|ведро|колод|水桶|井|balde|secchio|Eimer|Brunnen")
c("mine door/wheel/hook", r"\bwheel\b|\bhook\b|矿车|крюк|hook")
c("lake boat", r"\bboat\b|лодк|船(?!员)|barco|bateau|Boot\b")
c("cellar first power", r"basement|cellar|地下室|подвал|porão|sótano|Keller")
c("cart/walkers ch7", r"mine ?cart|minecart|矿车|вагонетк|carrito|carrinho|Lore\b")
