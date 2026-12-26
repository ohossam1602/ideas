import json,re,collections
R=[json.loads(l) for l in open('D:/Omar Games/games/013-bakery-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
G=[d for d in R if str(d['n']).startswith('P')]
calm=(r'relax|cosy|cozy|\bcalm|\bchill|peaceful|soothing|therapeutic|\bheal|unwind|\bzen\b|serene|meditat|de-?stress|stress.?free|anti.?stress|'
 r'entspann|gem\u00fctlich|beruhig|\bruhig|chillig|'
 r'd\u00e9ten|reposant|apaisant|\bcalme|'
 r'relaj|tranquil|acogedor|'
 r'relaxante|aconchegante|\bcalmo|'
 r'rilass|'
 r'\u0440\u0430\u0441\u0441\u043b\u0430\u0431|\u0440\u0430\u0441\u043b\u0430\u0431|\u0441\u043f\u043e\u043a\u043e\u0439|\u0443\u044e\u0442|\u0443\u0441\u043f\u043e\u043a\u0430\u0438\u0432|\u043c\u0435\u0434\u0438\u0442\u0430\u0442|\u0440\u0435\u043b\u0430\u043a\u0441|\u0447\u0438\u043b|\u0430\u043d\u0442\u0438\u0441\u0442\u0440\u0435\u0441|\u0440\u043e\u0437\u0441\u043b\u0430\u0431|\u0437\u0430\u0442\u0438\u0448|'
 r'relaks|odpr\u0119\u017c|odpr\u0119z|wyluz|spokoj|klid|pohod|'
 r'rahatla|huzur|sakin|dinlend|'
 r'comfy|comfort|wholesome|no pressure|pressure.?free|easy.?going|entschleunig|sans prise de t|\u043b\u0430\u043c\u043f\u043e\u0432|rahat(?!s)|\ud3b8\ud574|\ud3b8\ud558|\u3086\u3063\u304f\u308a|'
 r'therap|stress.?relie|no stress|without stress|stressless|low.?stress|mellow|laid.?back|wind down|comforting|estr\u00e9s|estres|estresse|odstres|odpo\u010din|\u043e\u0442\u0434\u043e\u0445\u043d|\u043e\u0442\u0434\u044b\u0445|\u0431\u0435\u0437 \u043d\u0430\u043f\u0440\u044f\u0433|\u8212\u670d|\u5b89\u9038|\u60a0\u54c9|\u5e73\u9759|\u307b\u3063\u3053\u308a|\u5fc3\u5730|\u7121\u5fc3|\ucc28\ubd84|'
 r'\u653e\u677e|\u653e\u9b06|\u6cbb\u6108|\u7597\u6108|\u7642\u7652|\u89e3\u538b|\u89e3\u58d3|\u4f11\u95f2|\u4f11\u9592|\u51cf\u538b|\u6e1b\u58d3|\u60a0\u95f2|\u60a0\u9592|\u4f5b\u7cfb|\u5b89\u9759|\u6e29\u99a8|\u6eab\u99a8|\u60ec\u610f|\u8212\u9002|\u8212\u9069|'
 r'\u7652|\u30ea\u30e9\u30c3\u30af\u30b9|\u306e\u3093\u3073\u308a|\u307e\u3063\u305f\u308a|\u843d\u3061\u7740|\u7a4f\u3084\u304b|\u3086\u3063\u305f\u308a|\u30c1\u30eb|'
 r'\ud790\ub9c1|\ud3b8\uc548|\uc5ec\uc720|\ub290\uae0b|\ud3c9\ud654|\uc794\uc794|'
 r'\u0e1c\u0e48\u0e2d\u0e19\u0e04\u0e25\u0e32\u0e22|\u0e0a\u0e34\u0e25|th\u01b0 gi\u00e3n|ontspan|gezellig|avslappn|mysig|afslapp|avslapp|hyggelig|rentout|kikapcsol|\u03c7\u03b1\u03bb\u03b1\u03c1')
c=re.compile(calm,re.I)
easy=re.compile(r'\u8f7b\u677e|\u8f15\u9b06',re.I)
a=[d for d in G if c.search(d['text'])]
b=[d for d in G if not c.search(d['text']) and easy.search(d['text'])]
print('good',len(G),'calm-words',len(a),'only qingsong',len(b))
import sys
if len(sys.argv)>1:
    for d in b:
        t=' '.join(d['text'].split()); m=easy.search(t); print(d['n'], t[max(0,m.start()-40):m.end()+40])
