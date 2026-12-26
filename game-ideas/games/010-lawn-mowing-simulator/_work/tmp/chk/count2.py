import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
N=[r for r in R if r['kind']=='negative']
def c(p): return [r for r in N if re.search(p,r['text'],re.I)]
price=c(r'not worth (the )?(\$|€|£)?\s?\d|not worth (it|the (price|money))|overpriced|too (expensive|pricey)|for (the|this|that) price|full price|wait (for|till|until) (a |it (is |goes )?)?(on )?sale|on (a )?sale|price (is|tag)|the price|\$\s?(25|30|20|29)|(25|30|20|29)\s?(\$|€|£|dollars|euros|bucks|pounds)|£\s?(25|30|20)|preis|teuer|trop cher|za drogo|cena|цена|дорог|价格|太贵|不值|値段|高い')
ctrl=c(r'keyboard|mouse|\bkb\b|\bm&k\b|wasd|tastatur|\bmaus\b|clavier|souris|klawiatur|myszk|мыш|клавиат|键盘|鼠标|キーボード|マウス|toetsenbord|teclado|\bcontrol|steuerung|sterowani|управлен|操作|コントロール|contrôle|manette|controller|gamepad')
same=c(r'repetit|repetiv|repeat|same (lawn|map|yard|job|garden|level|thing|few|\w+ (lawn|yard|garden|map)s?)|over and over|boring|bored|samey|monoton|langweil|eintönig|immer (wieder )?(das )?gleich|ennuy|répét|nud|powtarz|скуч|однообраз|одни и те|无聊|重复|單調|単調|飽き|aburrid|repetitiv|little content|not enough content|lack of content|few (maps|lawns|levels)|variety')
print('price',len(price)); print('controls',len(ctrl)); print('same',len(same))
import random
random.seed(5)
for r in random.sample(price,8): print(r['n'], r['text'][:200].replace(chr(10),' '))
