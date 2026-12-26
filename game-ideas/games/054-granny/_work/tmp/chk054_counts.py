import json, re
R=[json.loads(l) for l in open(r'D:/Omar Games/games/054-granny/_work/reviews/raw.jsonl',encoding='utf-8')]
R=[r for r in R if r['n']]
def c(label, pat):
    P=[r for r in R if r['kind']=='positive' and re.search(pat,r['text'],re.I)]
    N=[r for r in R if r['kind']=='negative' and re.search(pat,r['text'],re.I)]
    print(f"{label:12} pos {len(P):3} neg {len(N):3}")
    return P,N
c('speedrun', r'speed ?-?run|speedran|спидран|спідран|any%|速通|스피드런')
c('mods', r'\bmods?\b|modd|granny legacy|recaptured|мод(ы|ов|ами|ом|а)?\b|モッド|模组|모드')
c('childhood', r'childhood|as a kid|when i was (a )?(kid|little|child|\d)|nostalg|grew up|memories|детств|ностальг|infância|infancia|nostalgia|童年|小时候|어릴|dzieciń|çocuk')
c('achiev', r'achiev|достиж|conquista|logro|成就|업적|osiągni|başar')
c('multi', r'multiplayer|co-?op|мультипле|кооп|multijoueur|multijugador|联机|멀티|with (my )?friends? (online|together)|по сети|c друзьями')
c('cellar', r'spider (mom|mother|cellar|area|basement)|sewer|spider ?part|new area|паук|канализ|аракн|araña|aranha|蜘蛛|거미|pająk|örümcek')
c('steps', r'foot ?step|шаг(и|ов|ами)|passos|pasos|脚步|발소리|kroki|ayak ses|schritt')
c('pc_light', r'flash ?light|lantern|dark|brigh|light|фонар|темн|свет|ciemn|jasn|karanlık|escuro|oscur|黑|亮|어두|latarka')
c('tags_vr', r'\bVR\b|multiplayer tag|tag')
c('walk_self', r'(walk|move|moving|walking)s? (by|on) (itself|its own|himself)|auto ?walk|walks? (forward )?(by itself|on its own)|сам идет|сам ид[её]т|сама ид|anda sozinho|se mueve sol|chodzi sam|sam chodzi|kendi kendine')
