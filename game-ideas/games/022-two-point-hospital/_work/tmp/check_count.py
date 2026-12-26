import json, re, statistics

rows = [json.loads(l) for l in open('D:/Omar Games/games/022-two-point-hospital/_work/reviews/raw.jsonl', encoding='utf-8') if l.strip()]
neg = [r for r in rows if r['kind'] == 'negative']
pos = [r for r in rows if r['kind'] == 'positive']
print('rows neg', len(neg), 'pos', len(pos))


def hits(rs, pattern):
    rx = re.compile(pattern, re.I)
    return [r for r in rs if rx.search(r['text'])]


def show(name, pattern, rs, n=0):
    h = hits(rs, pattern)
    print(f'{name}: {len(h)}')
    if n:
        print('   ', ' '.join(r['n'] for r in h[:n]))

# likes
show('pos theme hospital', r'theme hospital|themehospital|\bTH\b|主题医院|主題醫院|テーマホスピタル|테마 ?병원|Тематическ|theme-hospital', pos)
show('pos nostalg', r'nostalg|情怀|情懷|ностальг|향수|童年', pos)
show('pos TH or nostalgia', r'theme hospital|themehospital|\bTH\b|主题医院|主題醫院|테마 ?병원|nostalg|情怀|情懷|ностальг|童年|bullfrog|牛蛙', pos)
# dislikes
show('neg gamepad', r'controller|gamepad|game pad|joystick|手柄|геймпад|컨트롤러|패드|steam ?deck', neg, 40)
show('neg sandbox sign-up', r'(sandbox|沙盒|샌드박스).{0,400}(account|sign ?up|register|newsletter|hospital pass|e-?mail|账号|帳號|注册|계정)|(account|sign ?up|register|newsletter|hospital pass|e-?mail).{0,400}sandbox', neg, 40)
show('neg award ceremony', r'award|ceremon|年度颁奖|颁奖', neg)
show('neg waiting/goal grind', r'wait(ing)? (for|around|out)|just wait|leave (the game|it) running|AFK|挂机|刷', neg)
show('neg prestige/gold star spam', r'gold(en)? (star|award)|prestige|certificate|medicine cabinet|金星|奖状|声望', neg)
show('neg repetit words', r'repetit|repeat|same (thing|rooms|level|stuff|over)|over and over|boring|bored|重复|重複|无聊|無聊|однообраз|반복|répétitif|repetitiv|wiederhol|monoton|repetit', neg)
show('neg dlc/price words', r'\bDLCs?\b|price|expensive|money grab|cash grab|追加|价格|價格|付费', neg)
show('neg no-fail words', r'(can.?t|cannot|no way to|impossible to) (lose|fail)|too easy|no challenge|no consequence|太简单|没有难度|简单', neg)
show('neg temperature', r'temperature|radiator|heat(ing|er)?|温度|暖气|暖氣', neg)
show('neg subtitle/language', r'subtitle|caption|turkish|türk|ukrainian|korean language|字幕', neg)

# cross-check of quotes used in the manual
for q in ['never ending, always sounding the same melody', 'I wish the systems would interact', 'Has anyone seen my pen',
          'half the joy of it', 'sucks you into it', 'no idea where the time went', 'escapism and wish fulfillment']:
    h = [r['n'] for r in rows if q.lower() in r['text'].lower()]
    print(q, '->', h[:5])
print('median hours_then neg', statistics.median([r['hours_then'] for r in neg if r['hours_then'] is not None]),
      'pos', statistics.median([r['hours_then'] for r in pos if r['hours_then'] is not None]))
