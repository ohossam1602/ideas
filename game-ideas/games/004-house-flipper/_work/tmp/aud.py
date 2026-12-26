import json, re, io
rows = [json.loads(l) for l in io.open('reviews/raw.jsonl', encoding='utf-8')]
A = r"podcast|audio ?book|own music|my music|spotify|подкаст|под музыку|слушать (музыку|что)|podcasty|słuch|escuchando|escuchar música|écouter|Musik hören|netflix|(watch|watching) (a |some )?(show|series|videos|youtube)|in the background|на фоне|播客|听歌"
B = r"(put|turn|open|blast|play|playing) (on |up )?(your |my |some )?(own )?(favou?rite )?(music|playlist)\b|open music|AC/DC|playlist"
C = r"listen(ing)? to"
pat = re.compile(A + "|" + B + "|" + C, re.I)
for r in rows:
    m = pat.search(r['text'])
    if m:
        t = r['text']
        s = max(0, m.start() - 70)
        print(r['kind'][0].upper(), r['n'], t[s:m.end() + 60].replace('\n', ' '))
