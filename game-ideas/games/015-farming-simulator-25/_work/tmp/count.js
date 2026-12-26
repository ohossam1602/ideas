const fs=require('fs');
const R=fs.readFileSync('reviews/raw.jsonl','utf8').split('\n').filter(Boolean).map(l=>JSON.parse(l));
const cats={
relax:/relax|calm|chill|zen|soothing|peaceful|stress|unwind|entspann|расслаб|спокой|релакс|relaxa|relaja|détend|détente|apaisant|relaks|odpręż|uspokaj|rahat|huzur|放松|休闲|治愈|のんびり|癒|힐링|pohod/i,
ground:/\brut(s|ted)?\b|mud|furrow|deformation|tire track|tyre track|schlamm|matsch|boden.?verform|грязь|грязи|колея|колеи|деформац|lama|barro|boue|ornière|błot|koleiny|çamur|泥|车辙/i,
graphics:/graphic|graphiqu|beautiful|gorgeous|scenery|visual|grafik|grafika|график|красив|bonit|lind[oa]|schön|sublime|magnifique|hermos|piękn|güzel|画面|画质|景色|美しい|아름/i,
mods:/\bmod(s|hub)?\b|моды|модов|модами|мод[аы]?\b|mody|modów|模组|MOD/i,
friends:/friend|co-?op\b|coop|together|with my (wife|husband|son|daughter|kids|dad|brother|girlfriend|boyfriend|partner)|freund|zusammen|друз|вместе|amigo|amis|znajom|kolegam|arkada|朋友|联机|친구/i,
grow:/from (a )?(small|nothing|scratch)|build(ing)? (up )?(my|your|a) (own )?(farm|empire)|grow(ing)? (my|your) farm|empire|progress|satisf|pride|proud|befriedig|erfolg|удовлетвор|прогресс|развив|satisfat|satisfaisant|satysfak|tatmin|成就感/i,
learn:/learn(ed|ing)? (a lot|so much|about|how)|real(life)? (farming|farmers|agricultur)|taught me|educat|viel gelernt|узна(л|ю|ёшь)|научил|aprend|apprend|uczy|öğren|学到|知识/i,
gps:/\bgps\b|auto.?steer|steering assist|lenkhilfe|headland|автопилот|helper(s)? (is|are)? ?(much )?(better|improved)|AI (is )?(much )?(better|improved)/i,
newstuff:/\brice\b|reis\b|arroz|\bриc|asian|asia map|hutan|baby animals|новые культур|spinach|new crops/i,
variety:/forestry|logging|production(s)? chain|constructions|factories|forstwirtschaft|лесозаготов|производств|produc[ct]ion|sylvicult|tartak|orman/i,
funny:/funny|lol\b|haha|hilarious|laugh|lustig|смешн|угар|engraçad|drôle|śmieszn|komik|flying|flew|launch(ed)? .*space/i,
sound:/sound|audio|music|radio|soundtrack|klang|geräusch|звук|музык|som\b|son\b|dźwięk|muzyk|ses\b|音/i,
};
const neg={
bugs:/bug|crash|glitch|broken|corrupt|freez|absturz|abstürz|баг|вылет|лаг|travament|plant(e|age)|błęd|zawies|hata|çök|闪退|崩|卡死/i,
perf:/performance|fps\b|stutter|optimi[sz]|lag\b|lags|frame.?rate|ruckel|оптимиз|тормоз|просадк|otimiz|saccad|klatk|optymaliz|kasma|帧|优化/i,
same:/same (game|as)|fs\s?22|farming simulator 22|re-?skin|copy.?paste|DLC (for|of) 22|wie ls ?22|тот же|same old|no new|nothing new|igual|mesmo jogo|identique|to samo|aynı/i,
ai:/\bAI\b|worker|helper|KI\b|helfer|ии\b|помощник|работник|ajudante|trabalhador|ouvrier|pracownik|işçi|AI/i,
price:/dlc|price|expensive|greed|season pass|money grab|cash grab|teuer|abzocke|дорог|жадн|цен[аы]|caro|cher\b|drog|pahalı|价格|贵/i,
mp:/multiplayer|server|co-?op\b|coop|online|mehrspieler|мультиплеер|сервер|multijoueur|multijogador|çok oyunculu|联机/i,
ui:/\bUI\b|menu|interface|user.?interface|hud\b|oberfläche|menü|интерфейс|меню|arayüz|界面/i,
learnwall:/tutorial|no (help|guide|explanation)|learning curve|explain|confus|don.?t know (how|what)|anleitung|erklär|обучени|туториал|непонятн|tutoriel|samouczek|öğretici|教程|新手/i,
contracts:/contract|mission|job\b|auftrag|aufträge|контракт|миссии|contrat|contrato|zleceni|kontrak|任务/i,
economy:/econom|money|profit|balance|unrealistic(ally)? (price|cheap)|too (easy|hard)|exploit|wirtschaft|geld|деньг|экономик|dinheiro|argent|pieniąd|para\b|经济|钱/i,
physics:/physic|kerb|curb|bordstein|flip(ped|s)?\b|bounce|glide|floaty|collision|физик|бордюр|física|physique|fizyk|fizik|物理/i,
fewer:/(fewer|less|missing|removed|cut) (\w+ ){0,3}(vehicle|machine|equipment|tractor|brand|content)|weniger (fahrzeuge|maschinen)|меньше техник|menos (veículos|máquinas)|moins de (véhicules|machines)/i,
empty:/empty|lifeless|dead (world|town|map)|soulless|npc|zombie|leblos|пуст|мертв|vazio|vide\b|pusty|boş|空荡/i,
goals:/boring|repetitive|repetiti|no (goal|purpose|story|reason|incentive|progression)|pointless|langweil|eintönig|скучн|однообраз|chato|ennuyeux|nudn|sıkıcı|无聊/i,
update:/(update|patch)(s|es)? (\w+ ){0,4}(broke|breaks|ruin|worse|destroy)|after (the )?(last |latest |new )?(update|patch)|seit dem (update|patch)|после обновлен|depois (da|do) (atualiza|patch)|depuis la mise à jour|po aktualizacji|güncellemeden sonra/i,
};
const tot={positive:0,negative:0};for(const r of R)tot[r.kind]++;console.log('totals',JSON.stringify(tot));
const run=(set,label)=>{console.log('== '+label);for(const [k,re] of Object.entries(set)){let c={positive:0,negative:0};for(const r of R){if(re.test(r.text||''))c[r.kind]++}console.log(k.padEnd(10),'pos',c.positive,' neg',c.negative)}};
run(cats,'liked topics');run(neg,'disliked topics');
