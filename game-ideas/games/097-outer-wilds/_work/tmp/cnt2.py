import json,re,random
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf8')]
random.seed(5)
T={'waiting':r'\bwait(ing|ed)?\b|等待|干等|ждать|ожидани|待つ|待ち|待た|warten|attendre|esperar|bekle',
'unskip':r'unskip|can.?t skip|cannot skip|skippable|跳过|пропустить|スキップ',
'autopilot':r'auto.?pilot|自动驾驶|автопилот|自動操縦|オートパイロット',
'voice':r'voice.?act|voiced|no voice|озвучк|配音|ボイス|voces|vertont|Sprachausgabe|doblaj|dublage|doublage',
'guide used':r'guide|walkthrough|攻略|гайд|прохождени|攻略サイト|Lösung|soluce|google|youtube',
'mod':r'\bmods?\b|мод\b|модов|模组|\bMod\b',
'watched ending':r'(watch|look).{0,40}(youtube|ending|video)|云通关|посмотре.{0,30}(ютуб|youtube|концовк)',
'map/lost':r'\blost\b|no map|minimap|迷路|заблуд',
'anglerfish':r'angler|鮟鱇|安康鱼|удильщик|рыб|アンコウ|baudroie|rape\b',
'2h/slow start':r'first (few |couple |two |three |2 |3 |5 )?hours|slow start|慢热|前两个小时'}
import sys
for n,p in T.items():
    q=re.compile(p,re.I)
    for pre in 'NP':
        h=[(d['n'],q.search(d.get('text') or d.get('review') or ''),d.get('text') or d.get('review') or '') for d in R if d['n'].startswith(pre)]
        h=[x for x in h if x[1]]
        print('##',n,pre,len(h))
        if len(sys.argv)>1 and pre==sys.argv[1]:
            for a,m,t in random.sample(h,min(8,len(h))): print('   ',a,t[max(0,m.start()-70):m.end()+90].replace('\n',' '))
