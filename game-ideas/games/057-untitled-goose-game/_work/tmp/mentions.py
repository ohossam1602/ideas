import json, re, sys
G = {
 'NfH': r"neighbou?rs? (back )?from hell|достать соседа|整蛊邻居|整蠱鄰居|整人邻居|地狱邻居|惡鄰|恶邻|komşu|vecinos? (del|desde el) infierno|sąsiad|böse nachbarn|vizinho|이웃|surprise neighbor|поймать соседа",
 'Goat': r"goat|模拟山羊|模擬山羊|симулятор козла|염소|simulador de cabra",
 'Hitman': r"hitman|хитман|杀手|agent ?47|에이전트 ?47|히트맨|ヒットマン",
 'MetalGear': r"metal gear|metal goose|solid snake|\bmgs\b|潜龙谍影|合金装备|메탈 ?기어|メタルギア|метал гир|metal geese",
 'BigWalk': r"big walk",
 'Cartoon': r"wallace|gromit|shaun the sheep|mr\.? ?bean|憨豆|looney|tom and jerry|tom & jerry|猫和老鼠|том и джерри",
 'Coop': r"overcooked|moving out|it takes two|胡闹厨房|双人成行|分手厨房",
}
rows = [json.loads(l) for l in open('reviews/raw.jsonl', encoding='utf-8') if l.strip()]
rows = [r for r in rows if r.get('n')]
for k, rx in G.items():
    print('#####', k)
    for r in rows:
        t = ' '.join((r.get('text') or '').split())
        m = re.search(rx, t, re.I)
        if m:
            print(r['n'], r['date'][:7], '|', t[max(0, m.start()-45):m.end()+45])
