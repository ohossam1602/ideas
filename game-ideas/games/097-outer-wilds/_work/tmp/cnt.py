import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf8')]
def c(p,pre):
    q=re.compile(p,re.I); return sum(1 for d in R if d['n'].startswith(pre) and q.search(d.get('text') or d.get('review') or ''))
for n,p in {'subnautica':'subnautica|深海迷航','majora':'majora|马祖拉|姆吉拉|мажор','nms':"no man.?s sky|无人深空|ノーマンズ",'myst':r'\bmyst\b|\briven\b','obra':'obra dinn|奥伯拉丁','ksp':'kerbal|坎巴拉|\\bksp\\b','forgotten':'forgotten city','witness':'the witness|见证者','firewatch':'firewatch|看火人','tunic':r'\btunic\b','interstellar':'interstellar|星际穿越','bluep':'blue prince|蓝途王子|蓝图王子','animal':'animal well|动物井','babel':'chants of sennaar|巴别塔圣歌','gonehome':'gone home','edith':'edith finch|艾迪芬奇|伊迪丝','minit':r'\bminit\b','sexy':'sexy brutale','zelda':'zelda|塞尔达|breath of the wild|旷野之息|荒野之息','portal':r'\bportal\b|传送门','spore':r'\bspore\b|孢子','journey':'风之旅人','disco':'disco elysium|极乐迪斯科','hollow':'hollow knight|空洞骑士','talos':'talos','stanley':'stanley','elden':'elden|souls'}.items():
    print(n,'P',c(p,'P'),'N',c(p,'N'))
