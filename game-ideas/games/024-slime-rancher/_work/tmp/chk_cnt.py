import json, re
P = r"D:/Omar Games/games/024-slime-rancher/_work/reviews/raw.jsonl"
R = [json.loads(l) for l in open(P, encoding="utf-8") if l.strip()]
pos=[r for r in R if r["kind"]=="positive"]; neg=[r for r in R if r["kind"]=="negative"]
print("pos",len(pos),"neg",len(neg), "langs", len({r["language"] for r in R}))
def c(rx, S):
    return [r["n"] for r in S if re.search(rx, r["text"], re.I)]
cute=r"\bcute|adorabl|charming|\bcutie|lindo|fofo|mignon|süß|niedlich|可爱|可愛|かわい|귀여|милы|tierno|precios|adorabil|carin"
print("cute pos", len(c(cute,pos)), "cute neg", len(c(cute,neg)))
sick=r"motion sick|nause|sick to my|motion-sick|dizzy|dizzi|headache|vomit|throw up|queasy|晕|酔|멀미|тошн|mareo|enjôo|nausé|übel"
s=c(sick,neg); print("sick neg", len(s))
coop=r"multi-?player|co-?op|with (my )?friends|2 ?players?|two players?|split ?screen|online play|联机|多人|マルチ|멀티|мультиплеер|кооп|multijugador|cooperativ|multijoueur"
print("coop pos", len(c(coop,pos)), "coop neg", len(c(coop,neg)))
mus=r"\bmusic|soundtrack|\bost\b|音乐|音樂|bgm|음악|музык|música|musique|musik|muzyk"
print("music pos", len(c(mus,pos)), "neg", len(c(mus,neg)))
broad=cute+r"|happy|smil|kawaii|\bsweet\b|милот|милаш|мила|милый|милые|萌|可愛|귀엽|귀욤|bonit|fofinh|kawai|süss|herzig|schattig|sevimli|tatlı|uroc|słod|roztom|söt|søt|roztom|aww|happi"
S=c(broad,pos); print("cute broad pos", len(S))
