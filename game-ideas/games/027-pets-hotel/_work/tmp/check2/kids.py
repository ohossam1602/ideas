import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
base=r'D:\Omar Games\games\027-pets-hotel\_work\reviews'
P={'all':r'\bkids?\b|\bchild\w*|\bdaughter|\bkiddo|toddler',
'english':r'\bson\b|\bsons\b|little (girl|boy|sister|brother)|nephew|niece|grand(son|daughter|kid)',
'german':r'\bkind(er|ern|es)?\b|tochter|sohn|nichte|neffe|enkel','french':r'enfant|ma fille|mon fils|gamin|gosse|les petits',
'spanish':r'niñ[oa]|\bhij[oa]s?\b|pequeñ[oa]s\b|sobrin','latam':r'niñ[oa]|\bhij[oa]s?\b|pequeñ[oa]s\b|sobrin','brazilian':r'crianç|\bfilh[oa]|sobrinh','portuguese':r'crianç|\bfilh[oa]|sobrinh',
'polish':r'dzieck|dzieci|c[oó]rk|\bsyn(a|owi)?\b|młodsz|maluch','russian':r'ребен|ребён|\bдет(и|ей|ям|ьми|ях)\b|детск|\bдоч|\bсын|малыш|ребят','ukrainian':r'дитин|діт[еия]|донь|донеч|\bсин(а|у|ові)?\b',
'schinese':r'孩|儿童|女儿|儿子|宝宝|小朋友|娃','tchinese':r'孩|兒童|女兒|兒子|寶寶|小朋友|娃','japanese':r'子供|こども|子ども|お子|娘|息子','koreana':r'아이(들|가|는|에게|랑)?\s|아들|딸|어린이',
'turkish':r'çocuk|kızım|oğlum','italian':r'bambin|figli|bimb','dutch':r'\bkind(eren)?\b|dochter|zoon','swedish':r'\bbarn\w*|dotter|\bson\b','norwegian':r'\bbarn\w*|datter|sønn','czech':r'dít|děti|dcer|\bsyn(a|ovi)?\b','hungarian':r'gyerek|lányom|fiam','finnish':r'lapsi|lapse|tytär|poika'}
hit=[]
for i,l in enumerate(open(base+r'\prologue.jsonl',encoding='utf-8')):
    r=json.loads(l); t=r['text']; lang=r['language']
    m=re.search(P['all'],t,re.I) or (lang in P and re.search(P[lang],t,re.I))
    if m: hit.append(i); print(i,lang,r['kind'][:3],'|',t[max(0,m.start()-30):m.end()+40].replace('\n',' '))
print(len(hit))
