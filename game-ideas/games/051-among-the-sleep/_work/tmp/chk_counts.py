import json,re,collections,random
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
R=[r for r in R if len(r['text'].strip())>0]
P=[r for r in R if r['kind']=='positive']; N=[r for r in R if r['kind']=='negative']
def cnt(rx,lst):
    c=[r for r in lst if re.search(rx,r['text'],re.I)]
    return len(c)
tests={
 'hug(pos)':(r'hug|обним|обня|拥抱|抱住|抱着|sarıl|abraz|umarm|câlin|serr[ae]r.{0,15}(ours|peluche)|abbracc', P),
 'crawl(pos)':(r'crawl|ползат|ползан|ползти|ползаю|ползает|爬行|emekl|gatea|gatinh|engatinh|krabb|ramper|rampant|raczk|gattona', P),
 'museum(pos)':(r'museum|музе|博物|müze|museo|museu|musée|muzeum', P),
 'VR(neg)':(r'\bVR\b|oculus|virtual reality|виртуальн|虚拟现实|VR', N),
 'save(neg)':(r'\bsav(e|es|ed|ing)\b|checkpoint|сохран|存档|保存|kayıt|kaydet|guard(ar|ad|a|ado)|salv(ar|a|amento)|speicher|sauveg|zapis', N),
 'sick(neg)':(r'sick|nause|motion|headache|vomit|dizz|тошн|укач|голов.{0,8}бол|晕|眩|吐|頭暈|mide|başım|maread|nauseab|enjoo|tontura|übel|schwindel|mal de|vertig|mdło', N),
 'sick(pos)':(r'sick|nause|motion sick|headache|vomit|dizz|тошн|укач|голов.{0,8}бол|晕|眩|吐|mide|maread|enjoo|tontura|übel|schwindel|vertig', P),
 'Amnesia':(r'amnesia|амнези|失忆症', R),
 'Outlast':(r'outlast|аутласт|逃生', R),
 'Alice':(r'\balice\b|алис|爱丽丝|alicia', R),
 'Slender':(r'slender|слендер', R),
 'Penumbra':(r'penumbra', R),
 'PapoYo':(r'papo', R),
 'LayersFear':(r'layers of fear|层层恐惧', R),
 'LittleNight':(r'little nightmares|小小梦魇', R),
 'GoneHome':(r'gone home', R),
 'SOMA':(r'\bsoma\b', R),
 'letsplay(pos)':(r"let'?s ?play|youtube|youtuber|pewdie|markiplier|летсплей|ютуб|播主|实况|游戏主播|videos? (of|about)|watched|viu? (um )?video|jacksepticeye|juegagerman|vegetta|kubz|yamimash", P),
}
for k,(rx,l) in tests.items():
    print(k,cnt(rx,l),'/',len(l))
