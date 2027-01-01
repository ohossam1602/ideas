import json,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if r['n'][0]=='N']; pos=[r for r in rows if r['n'][0]=='P']
L={
'vehicles/glider':r'golf|glid|unicycle|electric wheel|knight ?v|zip ?line|\brafts?\b|гольф|дельтаплан|планер|моноколес|高尔夫|滑翔|独轮车|平衡车|planör|deltaplane|asa delta|ala delta|카트|글라이더|グライダー|ゴルフ',
'sound':r'\bsounds?\b|music|audio|radio\b|звук|музык|радио|音乐|音效|声音|收音机|musik|\bses(ler)?\b|müzik|musique|sonido|m[uú]sica|\bsom\b|소리|음악|サウンド|音楽|dźwięk',
'worth money':r'worth (the|every|it|buying|a )|стоит (своих|денег)|值得|vale (cada|la pena|a pena|muito)|lohnt|parasını|paranın|vaut|warto|価値',
'free building words':r'freedom|creativ|свобод|自由|freiheit|özgür|libert|自由度|자유',
'weapons':r'weapon|\bgun|katana|crossbow|\bbow\b|chainsaw|оружи|武器|枪|waffe|silah|arme[s]?\b|무기|武器|broń|arma[s]?\b',
'nothing new':r'same (game|as the first)|nothing new|reskin|copy|换皮|没什么(新|变化|区别)|ничего нового|то же сам|aynı oyun|less content|lack of content|not enough content|мало контента|内容(太)?少',
'boring':r'boring|bored|repetitive|tedious|dull|скучн|однообраз|无聊|重复|langweil|sıkıcı|sıkıldı|ennuy|aburrid|repetitiv|répétit|지루|退屈|nudn|noios|chato',
'building clumsy':r'build.{0,80}(clunky|tedious|confus|annoying|frustrat|limited|buggy|janky|complicated|worse)|(clunky|tedious|confusing|annoying|frustrating|limited|buggy|janky|complicated).{0,40}build',
}
for k,p in L.items():
    rx=re.compile(p,re.I)
    print(f"{k:20} N {sum(bool(rx.search(r['text'])) for r in neg):4}  P {sum(bool(rx.search(r['text'])) for r in pos):4}")
