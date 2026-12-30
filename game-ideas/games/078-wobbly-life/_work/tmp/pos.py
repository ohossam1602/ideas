import json,re,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/078-wobbly-life/_work/reviews/raw.jsonl',encoding='utf8')]
P=[d for d in R if d['n'].startswith('P')]
T={
'friends':r"friend|freund|freinds|\bfreun|amig|\bami\b|\bamis\b|\bpote|朋友|好友|友達|друз|друг|arkada|kamar|přátel|przyjac|kumpl|친구|mates|partner|wife|husband|spouse|girlfriend|boyfriend|\bSO\b|multiplayer|co-?op|联机|多人",
'kids/family':r"\bkid|child|\bson\b|\bsons\b|daughter|grandson|nephew|niece|famil|little (brother|sister|one)|parent|\bkind(er)?\b|kinder|sohn|tochter|enfant|\bfils\b|\bfille\b|\bhijo|niñ|peque|filh|crian|menino|孩子|小朋友|妹妹|子供|息子|小[３5３]|小学|дет[еия]|ребен|çocuk|oğlum|děti|dcer|아이|아들|딸|초딩|잼민|bambin|kiddo|toddler",
'secrets/explore':r"secret|sectret|secrst|hidden|explor|discover|easter|geheim|entdeck|erkund|segredo|secreto|descubr|секрет|пасхал|исслед|探索|秘密|彩蛋|隠し|sekret|tajem|mystery|myster|gizem|scopr|cach[ée]",
'laugh/humour':r"laugh|funny|hilari|lustig|lach|witzig|engraç|gracios|divertente|risat|rire|drôle|rigol|笑|搞笑|смешн|fun+ie?st|comedy|humou?r|silly|goof",
'GTA without violence':r"\bgta|grand theft|gran theft",
'no violence/safe/no chat':r"violen|gewalt|violên|violenc|safe|wholesome|\bclean\b|no (in-?game )?chat|sin chat|no hay chat|nicht? gewalt|násil",
'updates/devs':r"update|uptade|updade|uptate|\bdevs?\b|developer|entwickler|dévelop|desarroll|desenvolv|更新|обнов|разраб|アプデ|güncelle",
'price fair':r"worth|cheap|great price|good price|bargain|value|preiswert|lohnt|wert\b|vale (muito )?a pena|pas cher|barato|rapport qualité|fair",
'split screen/couch':r"split|couch|same screen|local co|lokal|geteilt|画面分割|分屏|pantalla|écran partag|sofá|coop local|cooperativo local|shared screen",
'dress/vehicles/house/pets':r"cloth|outfit|costume|customi|\bpets?\b|vehicle|\bcars?\b|house|mansion|kleid|klamott|haustier|autos?\b|roupa|ropa|vêtement|véhic|veícul|\bcasa|одежд|машин|衣服|车|宠物|房|服|ペット|車|家",
'cute look':r"cute|adorable|graphi|grafi|colou?rful|art style|visual|süß|cartoon|lind[oa]\b|可爱|画风|可愛|mignon|carino|roztom",
'music/sound':r"music|musik|soundtrack|\bsound|musique|música|муз|音乐|bgm|\baudio",
'physics':r"physic|physik|físic|physique|fizik|fyzik|物理|физик|ragdoll|rag doll|rolldoll",
'relax':r"relax|chill|calm|stress|entspann|休闲|cozy|laid back|peace|odreag",
'space liked':r"space|weltraum|weltall|espaço|espacio|espace|太空|космос",
'jobs/variety':r"\bjobs?\b|\bquests?\b|mission|things to do|stuff to do|so much to|a lot to do|lots to do|content|arbeit|beruf|aufgabe|trabaj|trabalh|misi[oó]n|tarea|métier|工作|任务|内容|仕事|работ|задан|квест|abwechsl",
'arcade/mods':r"arcade|workshop|\bmods?\b|创意工坊|sandbox mode",
'Human Fall Flat compare':r"fall flat|fallflat|human flat|人类一败涂地|ヒューマン|휴먼",
# complaints inside positives
'C lag online':r"\blag|input delay|movement delay|\bping\b|卡\b|联机.{0,12}卡|延迟|connection|kicked out|disconnect",
'C timers/hard':r"timer|time limit|timed|zeitbegrenz|frustrat|too hard|difficult",
'C artifacts/fish luck':r"artifact|artefa|\brng\b|文物|артефакт|fishing",
'C wish >4 players':r"(more|only|max|limit).{0,25}(4|four|players|people)|4人まで|4 kiş|(4|four)[- ]player (max|limit)|6 jugadores|больше.{0,15}игрок",
'C wish chat':r"\bchat|voice|communicat|打字",
'C crossplay wish':r"cross|platform|plataform",
'C lost save':r"(lost|delet|gone|reset).{0,40}(save|progress|data|world)|(save|progress|data).{0,30}(lost|delet|gone)",
'C grabbing/controls':r"grab|control|steuer|手感|操作",
'C no inventory/carry':r"inventory|backpack|carry",
'C crash/bug':r"\bbugs?\b|bugg|glitch|crash|baggar|bugz",
'C motion sick':r"motion sick|puke|dizz|晕",
}
if __name__=='__main__':
    want=sys.argv[1:] 
    for k,rx in T.items():
        h=[d for d in P if re.search(rx,d['text'],re.I)]
        print(len(h),k)
        if want and any(w in k for w in want):
            for d in h:
                m=re.search(rx,d['text'],re.I); s=max(0,m.start()-60)
                print('   ',d['n'],d['text'][s:m.end()+70].replace('\n',' '))
