import json,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf8')]
def clean(t):
    t=re.sub(r'https?://\S+','<url>',t)
    t=re.sub(r'[═─━=\-_*~#▀▄█░▒▓■□☐☑✅✔️⬜🔲]{3,}',' ',t)
    return re.sub(r'\s+',' ',t).strip()
def est(t):
    c=0
    for ch in t:
        o=ord(ch)
        c+= 1.1 if o>0x2e80 else (0.45 if o>0x370 else 0.25)
    return c
kw=re.compile(r"""\d|bramble|hollow|twin|deep\b|giant|interloper|quantum|hearth|attlerock|white hole|black hole|probe|core|jelly|angler|fish|gabbro|chert|riebeck|esker|feldspar|solanum|slate|hal\b|hornfels|gossan|nomai|scout|signal|translat|log\b|suit|jetpack|oxygen|fuel|autopilot|meditat|marshmallow|save|key\b|button|mouse|controller|stranger|owl|echoes|dlc|dream|lantern|raft|fear|reduced|slide|vault|prisoner|vessel|coordinate|warp|sun station|supernova|eye of|statue|ghost matter|tower|observator|museum|sand|cactus|tornado|cyclone|orbital|cannon|launch|achiev|ending|banjo|music|andrew|prahlow|crash|bug|fps|patch|update|switch|deck|price|\$|€|mod\b|mods|bug|量子|黑洞|白洞|灰烬|余烬|双星|碎空|深巨|棘|木炉|闯入|幽灵|挪麦|宇宙之眼|飞船|空间站|太阳站|安康|琥珀|菲尔德|加布罗|切特|里贝克|埃斯克|索兰|记忆|雕像|面具|核心|坐标|跃迁|发射|日志|信号|探测|侦察|翻译|氧气|燃料|喷气|自动驾驶|手柄|键|冥想|外星|回声|眼的|DLC|梦|灯|鹿|猫头鹰|减少|惊吓|异星|幻灯|监狱|囚|结局|班卓|存档|乐|квант|чёрн|черн|терн|близнец|впадин|пучин|великан|гигант|камел|очаг|скиталец|чужак|номаи|номай|удильщик|рыб|маяк|огонь|зонд|корабл|скафандр|топлив|кислород|автопилот|клавиш|геймпад|мыш|длс|DLC|эхо|глаз|сов|плот|фонар|концовк|станци|пушк|координат|журнал|музык|脆|砂|双子|巨人|闇|イバラ|量子|ブラックホール|ホワイトホール|アンコウ|魚|ノマイ|宇宙船|酸素|燃料|ジェット|スーツ|航行|記録|瞑想|操作|パッド|キー|眼|流浪|DLC|ランタン|恐怖|エンディング|太陽|探査|블랙홀|양자|아귀|노마이|쌍둥이|가시|거인|우주선|산소|연료|제트|패드|키|명상|DLC|랜턴|공포|엔딩|눈|quanti|épin|sombr|sablier|hotte|creus|profond|scaphandre|manette|touche|clavier|souris|fin\b|musique|zarza|gemel|hueco|gigante|profund|mando|tecla|teclado|música|quântic|espinh|gêmeos|oco|gigante|controle|trilha|bernstein|düster|brüchig|tiefe|zwilling|taste|steuerung|musik|endung""",re.I)
out={'N':[],'P':[]}
def sents(t): return re.split(r'(?<=[.!?。！？…;；])\s*',t)
for r in rows:
    k=r['n'][0]
    if k=='N' and int(r['n'][1:])<=93: continue
    t=clean(r['text']); cjk=r['language'] in('schinese','tchinese','japanese','koreana')
    cap=(1500 if k=='N' else 1100)//(2 if cjk else 1)
    if len(t)>cap*1.25:
        head=t[:cap]; rest=t[cap:]; s=sents(rest); buf=[]
        for i,x in enumerate(s):
            if i==0 or kw.search(x): buf.append(x)
            elif buf and buf[-1]!='~': buf.append('~')
        t=head+'‖'+' '.join(buf)
    L='[%s|%s|%sh|%s%s%s] %s'%(r['n'],r['date'][2:7],r['hours_then'],r['language'][:4],'|refund' if r['refunded'] else '','|h%d'%r['helpful'] if r['helpful']>9 else '',t)
    out[k].append((r['n'],L,est(L)))
for k in 'NP':
    print(k,sum(x[2] for x in out[k]))
    f=0;cur=[];s=0
    for n,L,e in out[k]:
        if s+e>23000 and cur:
            f+=1; open('tmp/r-%s%02d.txt'%(k,f),'w',encoding='utf8').write('\n'.join(cur)); cur=[];s=0
        cur.append(L); s+=e
    f+=1; open('tmp/r-%s%02d.txt'%(k,f),'w',encoding='utf8').write('\n'.join(cur)); print(f)
