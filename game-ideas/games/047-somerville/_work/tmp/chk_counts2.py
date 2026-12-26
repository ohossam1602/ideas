import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in R if r['kind']=='positive' and r.get('n')]
neg=[r for r in R if r['kind']=='negative' and r.get('n')]
def m(rs,pat):
    p=re.compile(pat,re.I)
    return [r for r in rs if p.search(r.get('text') or '')]
def c(rs,pat): return len(m(rs,pat))
price=r'too short|very short|short game|\bshort\b|expensive|overpriced|\bprice\b|not worth|\$ ?\d|\d ?\$|for the money|дорог|цена|коротк|价格|太短|小时|時間|値段|preço|curto|caro|precio|corto|court|trop cher|zu kurz|teuer|kısa|pahalı'
print('neg price/short', c(neg,price))
print('pos price/short', c(pos,price))
print('neg puzzle', c(neg,r'puzzle|головолом|загадк|谜题|解谜|パズル|rompecabeza|quebra|énigme|rätsel|bulmaca'))
print('pos no-words variants', c(pos,r'no words|without words|wordless|no (ui|hud)\b|no interface|without (any )?(ui|hud|words|dialog)|no display|no text|no dialog|no dialogue|no talking|no speech|not a (single )?word|без слов|без диалог|没有对话|无对白|没有文字|没有台词|ohne worte|sin (diálogos|palabras)|sem (diálogos|palavras)|sans (dialogue|paroles)|diyalog yok'))
print('both country', c(pos+neg,r'\bengland\b|british|\bbritain\b|english countryside|\bUK\b|англи|британ|英国|英格兰'))
print('neg trial/death chase', c(neg,r'chase|погон|追逐|追赶|persegui|persecu|poursuite|verfolg|kovala'))
print('both cave strict', c(pos+neg,r'\bmines\b|\bthe mine\b|\bcave|tunnel|\bunderground\b|шахт|пещер|туннел|тоннел|подземель|矿|洞穴|坑道|洞窟|地下'))
print('neg refunded', sum(1 for r in neg if r.get('refunded')), 'all refunded neg incl no-text', sum(1 for r in R if r['kind']=='negative' and r.get('refunded')))
import statistics
rf=[r['hours_then'] for r in neg if r.get('refunded') and r.get('hours_then') is not None]
print('refunded median h', statistics.median(rf), sum(1 for x in rf if x<1), len(rf))
