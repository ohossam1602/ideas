import json,re,random,sys
R=[json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')]
N={ # negative themes
'repeat':r'repetiti|repetet|monoton|over and over|same (thing|puzzle|type|kind|basic)|tedious|tedium|重复|千篇一律|単調|同じ(よう|パズル|こと)|однообраз|одно и то же|répétiti|répète|eintönig|wiederhol|immer (das )?gleich|반복|똑같',
'story':r'no (real |actual )?(story|plot|narrative|lore)|(story|plot|narrative)|剧情|故事|ストーリー|物語|сюжет|histoire|scénario|Geschichte|Handlung|스토리|historia|trama',
'pretent':r'preten[ts]|pseudo|snob|smug|arrogan|full of itself|up its own|wank|假大空|装逼|裝逼|故弄玄虚|自命不凡|претенц|псевдо|пафос|prétenti|prétenci|überheb|意識高い|허세',
'rules':r'explain|no (hint|instruction|tutorial|guidance|clue)|tutorial|引导|教程|教学|提示|説明|ヒント|チュートリアル|подсказ|объясн|туториал|обучен|explication|expliqu|erklär|Hinweis|설명|힌트',
'sick':r'motion.?sick|nause|dizz|vomit|headache|migraine|晕|暈|眩晕|吐了|想吐|恶心|酔|укачива|тошн|голов[аыу] бол|mal des transports|nausée|mal de t|übel|kotz|멀미|어지|mareo',
'slow':r'slow|walking speed|snail|fast.?travel|太慢|缓慢|慢吞吞|遅い|遅く|медленн|lent[es]?\b|langsam|느리|느려',
'ending':r'ending|\bfin\b|endings|the end\b|结局|結局|エンディング|концовк|финал|Ende\b|엔딩|anti-?clima',
'redo':r'(previous|last) (puzzle|one|panel)|re-?(do|solve|enter|draw|input)|turns? (itself )?off|上一(题|個|个|道)|前の(問題|パズル)|предыдущ|précédent|vorherig|vorige|이전',
'colour':r'colou?r.?blind|色盲|色弱|дальтон|daltoni|farbenblind|색맹|색약|色覚',
'sound':r'deaf|hearing|tone.?deaf|sound puzzle|audio puzzle|bird|听力|音痴|音盲|声音|听音|聴覚|音の|音階|звук|птиц|слух|oiseau|Vogel|Vögel|소리',
'flash':r'epilep|seizure|flash|flicker|strobe|癫痫|闪|光敏|てんかん|点滅|эпилеп|мига|мерца|épilep|간질|광과민',
'price':r'\$ ?\d|\d+ ?(€|\$|USD|dollar|euro)|price|expensive|overpriced|价格|太贵|原价|定价|値段|高い|цен[аыуе]|дорог|prix|cher\b|teuer|Preis|가격|비싸',
'music':r'no (background )?music|music|soundtrack|背景音乐|音乐|BGM|配乐|音楽|музык|musique|Musik|음악|브금',
'challenge':r'challenge (room|area|puzzle|achiev|ending|mode)|the challenge\b|\"challenge\"|timed|time limit|timer|record player|限时|留声机|音乐盒|時間制限|タイムアタック|蓄音機|на время|граммофон|таймер|chrono|Zeitlimit|시간 ?제한',
'map':r'no map|\bmap\b|get(ting)? lost|got lost|地图|迷路|マップ|地図|迷子|карт[аыу]|заблуд|carte|Karte|지도|길치',
'bug':r'crash|\bbugs?\b|glitch|stutter|fps drop|freez|savegame|save file|闪退|卡死|存档|掉帧|バグ|クラッシュ|セーブ|вылет|баг[иа]?\b|завис|plant(e|é)|absturz|버그|튕|soft.?lock',
'env':r'environmental puzzle|obelisk|方尖碑|黑曜石|石柱|环境谜题|環境謎題|環境パズル|風景パズル|オベリスク|обелиск',
'talos':r'talos|塔洛斯|タロス|талос',
'mobile':r'phone game|mobile (game|app)|tablet|iphone|ipad|手机|スマホ|мобил|téléphone|Handy(spiel)?\b|핸드폰|모바일',
'guide':r'guide|walkthrough|look(ed|ing)? (it )?up|youtube|攻略|гайд|прохожден|Lösung im|공략',
'rude':r'jonathan|johnathan|\bblow\b|吹哥|ブロウ|Блоу|블로우'}
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 7)
def run(kind,names,k,w):
    base=[d for d in R if d['kind']==kind]
    for n in names:
        p=re.compile(N[n],re.I); H=[(d,p.search(d['text'])) for d in base]; H=[h for h in H if h[1]]
        print(f"\n## {n} {kind}: {len(H)} of {len(base)}")
        for d,m in random.sample(H,min(k,len(H))):
            a=max(0,m.start()-w); print(f"{d['n']}: {re.sub(chr(10),' ',d['text'][a:m.end()+w])}")
if __name__=='__main__':
    if sys.argv[1]=='count':
        for n,p in N.items():
            c={'negative':0,'positive':0}
            for d in R:
                if re.search(p,d['text'],re.I): c[d['kind']]+=1
            print(n,c)
    else:
        kind,names,k,w=sys.argv[1],sys.argv[3].split(','),int(sys.argv[4]),int(sys.argv[5]); run(kind,names,k,w)
