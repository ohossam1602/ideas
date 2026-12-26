import json, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
R = [json.loads(l) for l in open(sys.argv[1] + '/_work/reviews/raw.jsonl', encoding='utf-8') if l.strip()]
def count(name, pat):
    rx = re.compile(pat, re.I)
    h = [r for r in R if rx.search(r['text'])]
    n = [r for r in h if r['kind'].startswith('neg')]; p = [r for r in h if r['kind'].startswith('pos')]
    print(name, 'neg', len(n), 'pos', len(p))
    return h
w = count('wide', r'ultra.?wide|21\s?:\s?9|32\s?:\s?9|wide ?screen|wide resolution|super ?wide|带鱼屏|ультрашир|широкоформат|ウルトラワイド|와이드')
count('co-op', r'co-?op\b|multi-?player|coop|friends? (to|could|can) (play|join)|online|联机|мультиплеер|кооп|マルチ|멀티|合作')
count('dessert-drink', r'dessert|pastr|baking|bakery|drinks?\b|cocktail|beverage|甜点|甜品|饮料|десерт|напит|Nachtisch|Dessert|postre|デザート|飲み物|디저트')
count('motion', r'motion ?sick|nause|dizz|seasick|晕|тошн|укачи|酔|멀미|kinetos')
count('dish-wash', r'dish ?wash|wash(ing)? (the )?(dishes|pans|pots|up)|洗碗|洗盘|мыть|посудомо|abwasch|spül|vaisselle|皿洗い|설거지')
count('crash-bug', r'bug|glitch|crash|freez|soft ?lock|stuck|broken|баг|вылет|зависа|卡死|闪退|不具合|버그|Fehler|absturz|plant')
print('--- extra')
base = re.compile(r'ultra.?wide|21\s?:\s?9|32\s?:\s?9|wide ?screen|wide resolution|带鱼屏|ультрашир|широкоформат|ウルトラワイド|와이드', re.I)
extra = re.compile(r'3440|2560 ?[x×*] ?1080|5120|aspect ratio|超宽|寬螢幕|宽屏|解像度|解析度|해상도|соотношени|21/9|32/9|format d.écran|Seitenverhältnis|21 9', re.I)
for r in R:
    if not base.search(r['text']) and extra.search(r['text']):
        m = extra.search(r['text']); print(r['n'], r['kind'][:3], r['text'][max(0,m.start()-60):m.start()+60].replace('\n',' '))
