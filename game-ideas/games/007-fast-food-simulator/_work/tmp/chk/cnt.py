import json,re
rows=[json.loads(l) for l in open('../../reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r['n']]
pats={
 'music': r"music|musique|musik|música|muzyk|музык|음악|음원|bgm|BGM|音楽|音乐|音樂|müzik|muziek|musica",
 'motion': r"motion.?sick|sick(ness)? (from|while)|nause|naus[ée]|mareo|mareou|enjoo|tontura|cinetose|übel|schwindel|кинетоз|тошн|укач|멀미|酔い|酔う|晕|暈|mide|bulantı|mdło|chorob. lokom|mal des transports|misselijk|dizzy|vertige|vertigo|headache|Kopfschmerz",
 'ai': r"\bAI\b|A\.I\b|\bKI\b|KI-|\bIA\b|ИИ|нейросет|нейронк|인공지능|AI生|AI绘|AI圖|AI图|AI畫|AI画|yapay zeka|sztuczn",
 'coop': r"friend|with my|co-?op|freund|ami\b|amis\b|potes|amigo|przyjaci|znajom|друз|친구|友達|フレンド|朋友|arkada|team|together|multi|coworker|co-worker|wife|husband|partner|brother|sister|daughter|son\b|zusammen|ensemble|juntos",
 'silence': r"update|updat|abandon|dead|abandonn|verlassen|tot\b|mort|abandonad|porzuc|martw|заброш|обновл|업데이트|버려|アップデート|更新|棄|güncelle|développeur|dev\b|devs|entwickler",
 'level15': r"15|solo|alone|single|allein|seul|sozinh|solit|один|혼자|一人|ソロ|单人|單人|tek ba",
 'price': r"price|preis|prix|precio|preço|cena|цен|가격|値段|价格|價格|fiyat|\$|€|money|worth|buy|sale",
}
import sys
for k,p in pats.items():
    rx=re.compile(p,re.I)
    hn=[r for r in rows if r['kind']=='negative' and rx.search(r['text'])]
    hp=[r for r in rows if r['kind']=='positive' and rx.search(r['text'])]
    print(k,'neg',len(hn),'pos',len(hp))
