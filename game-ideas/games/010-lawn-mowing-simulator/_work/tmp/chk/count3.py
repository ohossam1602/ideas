import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def c(p,S=R): return [r for r in S if re.search(p,r['text'],re.I)]
s=c(r'\bsounds?\b|\baudio\b|\bmusic\b|soundtrack|\bsong\b|\bsfx\b|\bton\b|musik|geräusch|\bsound|musique|bruit|dźwi|muzyk|звук|музык|音乐|声音|音效|音楽|サウンド|sonido|música|som\b')
print('sound mentions',len(s))
pod=c(r'podcast|audio ?book|hörbuch|hörspiel|spotify|youtube|netflix|own music|my music|music in the background|série|film|movie|audiobook|подкаст|播客|ポッドキャスト',[r for r in R if r['kind']=='positive'])
print('podcast etc positive',len(pod))
co=c(r'co-?op|multiplayer|multi-player|mit freunden|with friends|with a friend|kooperativ|mehrspieler|кооп|联机|合作',[r for r in R if r['kind']=='positive'])
print('coop positive',len(co), 'all',len(c(r'co-?op|multiplayer|multi-player|mit freunden|with friends|with a friend|kooperativ|mehrspieler|кооп|联机|合作')))
dad=c(r'\bdad\b|father|papa|vati|père|tata\b|отец|папа|爸',[r for r in R if r['kind']=='positive'])
print('dad positive',len(dad))
pro=c(r'i (work|am) (as )?(a )?(landscaper|gardener|groundskeeper|greenkeeper|mechanic)|for a living|lawn (care )?(company|business|service)|landscaping (company|business)|golf course|i mow (lawns|grass) (for|as)',[r for r in R if r['kind']=='positive'])
print('professionals positive',len(pro))
pod2=c(r'podcast|audio ?book|hörbuch|hörspiel|spotify|youtube|netflix|own music|my music|my own (music|playlist)|playlist|listen(ing)? to|in the background|watch(ing)? (a )?(tv|show|video|movie|film|series)|radio|série|подкаст|播客|ポッドキャスト|audiobook|słuch|muzyk',[r for r in R if r['kind']=='positive'])
print('podcast wide positive',len(pod2))
