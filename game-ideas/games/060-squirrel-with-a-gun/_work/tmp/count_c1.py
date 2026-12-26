import json,re
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
pats={
 'music': r'music|soundtrack|sound track|\bsongs?\b|\bost\b|musik|musique|m[uú]sica|musica|музык|саундтрек|песн|音楽|BGM|音乐|配乐|음악|muzyk|trilha',
 'saving': r'sav(e|ing|es)\b|autosave|auto-save|checkpoint|progress (is )?(lost|gone)|lost (my |all )?progress|speicher|sauvegard|guardad|сохран|保存|セーブ|存档|저장|zapis|salvar|salvament',
 'camera': r'camera|\bcam\b|kamera|cam[eé]ra|c[aá]mara|c[aâ]mera|камер|カメラ|视角|镜头|카메라|kamer',
 'pride': r'pride|lgbt|woke|\bgay\b|trans\b|rainbow flag|политик|повест|ЛГБТ|彩虹|骄傲|프라이드|プライド|propaganda|agenda|politi',
 'boss': r'\bboss|tank|panzer|\bfather\b|char\b|tanque|танк|босс|戦車|坦克|보스|czołg|carro armato',
}
from collections import Counter
for name,p in pats.items():
    rx=re.compile(p,re.I)
    neg=[r for r in R if r['kind']=='negative' and rx.search(r.get('text',''))]
    pos=[r for r in R if r['kind']=='positive' and rx.search(r.get('text',''))]
    print(name,'negative',len(neg),'positive',len(pos))
