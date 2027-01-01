import re,os
G='/home/claude/gmwork/games/043-visage/'
os.chdir(G+'_work/tmp'); exec(open('judge.py',encoding='utf-8').read()); os.chdir(G)
t=open('09-what-players-disliked.md',encoding='utf-8').read()
a='18 more up to November 2020, 16 later'; assert t.count(a)==1
open('09-what-players-disliked.md','w',encoding='utf-8').write(t.replace(a,'18 more up to October 2020, 16 later'))
rep=YES['n-repeat']; print('repeat per later 100',[sum(a<x<=a+100 for x in rep) for a in range(110,995,100)])
bor=YES['n-borrow']; print('borrow',[sum(a<x<=a+100 for x in bor) for a in range(110,995,100)])
# table: (point, side, words, hits, counted)
rows=[
('09-1 no idea what to do','neg','what to do, where to go, guide, walkthrough, hint, clue, puzzle, aimless, in circles, stuck, confusing, obtuse, cryptic, figure out; 攻略 引导 提示 线索 谜题; гайд, подсказ-, непонятн-, загадк-; Rätsel, Hinweis, Lösung; 공략 힌트 퍼즐; ヒント 迷 謎; rehber, ipucu; soluce, énigme; guía, pista, dica','646',len(YES['n-lost'])),
('09-1, said by fans','pos','the same list','507',len(YES['p-lost'])),
('09-2 boring or not frightening','neg','boring, tedious, dull, monotonous, repetitive, slog, sleep, lame, not + scary/fear/tension, fear + gone/lost; 无聊 不恐怖 不吓人 枯燥; скуч-, нудн-, не страшн-; langweil-, nicht gruselig; 지루 안 무섭; 退屈 怖くない; sıkıcı; ennuy-, chiant; aburri-, no da miedo, chato','440, narrower 405',len(YES['n-bore'])),
('09-3 controls, bag, doors','neg','inventory, controls, interface, mechanics, button, mouse, door, clunky, janky, pick up, drop, hands; 操作 物品栏 按键 开门; управлени-, инвентар-, двер-; Steuerung, Inventar, Türen; 조작 인벤; 操作 ドア; kontrol, envanter; maniabilité, inventaire; controles, inventario, puertas','568, narrower 441',len(YES['n-ctrl'])),
('09-3, said by fans','pos','the same list','431, narrower 286',len(YES['p-ctrl'])),
('09-4 bugs, crashes, saves','neg','bug, glitch, crash, corrupt, broken, freeze, save, stutter, fps, softlock, unplayable; 崩溃 闪退 存档 卡死; баг, вылет, сохранени-; Absturz, Fehler, Spielstand; 버그 세이브; バグ セーブ; hata, kayıt; plante, sauvegarde; error, guardad-, partida','329',len(YES['n-bug'])),
('09-4, said by fans','pos','the same list','273',len(YES['p-bug'])),
('09-5 slow, long scenes','neg','slow, walk, run, sprint, speed, backtracking, drag, skip, loading, too long; 慢 跑图 拖沓; медленн-, скорост-, долг-; langsam, laufen; 느리 속도; 遅 移動; yavaş; lent, vitesse; lento, velocidad, devagar','261, narrower 221',len(YES['n-slow'])),
('09-6 sanity, lamps, supplies','neg','sanity, bulb, lighter, candle, pill, switch on lights, light source, resource; 理智 san值 灯泡 打火机 蜡烛 开灯; рассуд-, лампоч-, зажигалк-, свеч-; Verstand, Glühbirne, Feuerzeug, Licht; 정신력 전구 라이터; 正気 電球 ライター; akıl, ampul, ışık; lumière, briquet; cordura, luz, vela','310',len(YES['n-san'])),
('09-7 story, ending','neg','story, plot, ending, narrative, lore; 剧情 故事 结局; сюжет, истори-, концовк-; Geschichte, Handlung, Ende; 스토리 결말; ストーリー 話; hikaye, senaryo; histoire, scénario, fin; historia, final, trama','305',len(YES['n-story'])),
('09-8 unfair, random or repeated deaths','neg','die, death, kill, dead, game over, insta-, one-shot; 死 秒杀 被杀; умира-, смерт-, убива-; sterben, Tod; 죽 즉사; 死 殺; öl-; mort, tuer; muer-, morir, morr-','284, narrower 216',len(YES['n-death'])),
('09-9 price','neg','list in section 12 of the notes (round 3): price, money, sale, refund, worth, expensive and the like','see notes',len(YES['n-price'])),
('09-10 dark, flashes, eyes','neg','dark, brightness, gamma, can\'t see, flash, flicker, headache, nausea, eyes, epilepsy, subtitle, field of view; 太黑 看不清 头疼 晕 眼睛; темн-, не видно, глаз; dunkel, Kopfschmerz, Augen; 어두 멀미; 暗 見え 酔; karanlık, göz; sombre, yeux; oscur-, mareo, ojos','230',len(YES['n-dark'])),
('09-11 the same tricks','neg','repeat, repetitive, over and over, the same + trick/scare/sound, every time, wears off, predictable, used to; 重复 同样的 套路 习惯了; повтор, одно и то же; wiederhol-, immer gleich; 반복 똑같; 同じ 慣れ; tekrar, aynı; toujours les mêmes; repetitiv-, siempre','166',len(YES['n-repeat'])),
('09-12 second half weaker','neg','second/third/last + half/chapter/part, chapter 3, chapter 4, Rakan, hospital, tapes, VHS, Dwayne; 第三章 医院 录像带 后期; глава 3, Ракан, больниц-, кассет-; Krankenhaus, letztes Kapitel; 라칸 병원; ラカン 病院; son bölüm; hôpital; último capítulo','97',len(YES['n-second'])),
('09-12, said by fans','pos','the same list','136',len(YES['p-second'])),
('09-13 borrowed ideas','neg','cliche, rip-off, copy, generic, original, stole, seen before, clone, trope, inspired, Layers of Fear, Silent Hill 4; 抄 模仿 套路 老套; клише, копи-, штамп; Klischee, Kopie; 클리셰 짜깁기; パクリ ありがち; klişe, kopya; pompé; refrito','99',len(YES['n-borrow'])),
('09-14 promises, silence','neg','VR, virtual reality, abandoned, promise, updates, patch, fix, support, silence, Kickstarter, backer; 更新 弃坑 承诺; обновлен-, заброс-, обеща-; versproch-; 업데이트 약속; アップデート; güncelle-; promes-, actualiz-','86',len(YES['n-early']|YES['n-laterprom'])),
('09-15 no hands, faces','neg','no hands/arms/body, floating, telekinesis, invisible, face/model + ugly/stiff/PS2; 没有手 建模; без рук, модел-, телекинез; schweb-, Gesicht; 손이 없; 手がない; sin manos, levita','27',len(YES['n-body'])),
('09-15, said by fans','pos','the same list','17',len(YES['p-body'])),
('09-16 pause','neg','pause, ESC; 暂停; пауз-; 일시정지; ポーズ 一時停止; duraklat','17',len(YES['n-pause'])),
('09-16, said by fans','pos','the same list','34',len(YES['p-pause'])),
('08-1 dread, tension, atmosphere','pos','atmosphere, tension, suspense, dread, immersive, uneasy, unsettling, eerie, creepy, on edge, anxiety, stress, mood; 氛围 气氛 紧张 压抑 沉浸; атмосф-, напряж-, жутк-; Atmosphäre, Stimmung, Spannung; 분위기 긴장; 雰囲気 緊張; atmosfer, gerilim; ambiance, angoiss-; ambient-, tensión','506',len(YES['p-dread'])),
('08-2 very frightening','pos','scariest, terrifying, scared, scary, creepy, pants, heart attack, nightmare, scream, cannot sleep/finish/play; 恐怖 吓 害怕 尿 心脏 不敢; страшн-, пуга-, кирпич, инфаркт; Angst, grusel-, erschreck-; 무서 쫄 심장; 怖 ビビ; kork-; peur, flipp-; miedo, terror, asust-, medo','875, narrower 690',len(YES['p-fr2'])),
('08-3 house, graphics','pos','graphics, visuals, realistic, detail, textures, lighting, house/home/environment + design/feels/good words; 画面 画质 建模 场景 细节 真实; график-, визуал-, реалист-, дом; Grafik, Haus, Detail; 그래픽 디테일; グラフィック リアル; grafik, gerçekçi; graphismes, maison; gráficos, casa, detalle','471, second list 276 more',len(YES['p-house'])),
('08-5 story','pos','the list of 09-7','397',len(YES['p-story'])),
('08-7 restraint, no cheap shocks','pos','jump scare in any spelling, cheap scare/trick/shock; 突脸 跳脸 高能; скример, скрим-; Schockmoment; 점프스케어 갑툭튀; ジャンプスケア びっくり; screamer; susto barato','212',len(YES['p-js'])),
('08-9 riddles','pos','puzzle, riddle, clue, challenge, hand-holding, figure out, brain; 解谜 谜题 探索 烧脑; загадк-, головолом-, логи-; Rätsel; 퍼즐 단서; 謎 パズル; bulmaca; énigme; acertijo, enigma, desafi-','384',len(YES['p-riddle'])),
('08-10 chapters differ','pos','each/every/different + chapter/story/ghost, chapter + unique/different/style, variety, diverse; 每章 不同 风格; разн- + глав-, разнообраз-; abwechsl-, verschieden; 챕터마다 다양; それぞれ 各章; her bölüm, farklı; chaque chapitre; cada capítulo, variad-','162',len(YES['p-chap'])),
('08-12 jokes, secrets','pos','humor, funny, joke, laugh, easter egg, secret, cocoa, alien, shotgun, disco, dance, 302; 彩蛋 搞笑 跳舞 可可 外星; пасхал-, юмор, смешн-; lustig, geheim; 이스터 웃; 笑 ダンス; humour, drôle; risa, chiste, piada','155',len(YES['p-joke'])),
('08-13 friends','pos','friend, wife, husband, girlfriend, brother, together, Discord, stream; 朋友 一起 室友 直播; друз-, вместе, девушк-; Freund, zusammen; 친구 같이; 友 一緒; arkadaş, birlikte; copain, ensemble; amig-, juntos, namorad-','197','%d, and %d on a stream'%(len(YES['p-friend']),len(YES['p-stream'])))]
tab='''## 12. How the "how often" figures of 08 and 09 were counted

Counted again on 2027-01-02 over the whole texts of the 995 negative and 997 positive reviews. For each point a script printed every review with a word of the list; every hit was read in its place, doubtful ones in up to five places, and counted only when it says the thing. The table gives the main words; the complete lists (search patterns) are in `_work/how-often/words.py`, the script is `_work/how-often/count.py`, the counted review numbers are in `_work/notes.md` ("RECOUNT"). "Narrower" = a second, shorter list whose hits were read again. Limits: one reader, hits read in their place and not always as a whole review, languages outside the lists only by chance: the figures are lower limits.

| Point | Reviews | Main words | Reviews with a hit | Counted |
|---|---|---|---|---|
'''+''.join('| %s | %s | %s | %s | %s |\n'%r for r in rows)+'''
Plain word counts (hits not judged), positive reviews:

| Point | Words | Hits |
|---|---|---|
| 08-4 sound, music | sound, soundtrack, music, audio, ost, noise; 音效 声音 音乐 配乐; звук, музык-, саунд; Geräusch, Musik; 소리 사운드 음악; 音楽; müzik; sonido, música, som; musique, bruit | 234 (another list of the last check: 247) |
| 08-6 P.T. | P.T., PT, Silent Hills, playable teaser | 150 |
| 08-7 jump scares at all | jump scare, cheap scare and the same words in Chinese, Russian, Korean, Japanese, French | 203 (last check: 198 to 205) |
| 08-8 random events | random, unpredictable; 随机; случайн-, рандом, непредсказ-; zufäll-; 랜덤; ランダム; rastgele; aléatoire, aleatori-, imprevis- | 75 (last check: 81) |
| 08-11 light | lamp, candle, lighter; 灯泡 打火机 蜡烛 开灯 关灯; ламп-, свеч-, зажигалк-; Kerze, Feuerzeug; 전구 라이터; 電球 ライター; mechero, isqueiro | 91 (earlier lists: 101 to 117) |
| 08-15 performance | optimized, performance, fps, frame rate; 优化 帧; оптимиз-; 최적화; 最適化; optimiza-, otimiza- | 31 (last check: 33) |
'''
t=open('12-sources.md',encoding='utf-8').read()
ids=re.findall(r'filedetails/\?id=(\d+)',open('images/index.md',encoding='utf-8').read())
ids=sorted(set(ids)-{'1534593698'}); assert len(ids)==17
a='Each one is named with its picture in `images/index.md`.'; assert t.count(a)==1
t=t.replace(a,a+'\n\nThe 17 community pages: https://steamcommunity.com/sharedfiles/filedetails/?id= followed by '+', '.join(ids)+'.')
open('12-sources.md','w',encoding='utf-8').write(t.rstrip('\n')+'\n\n'+tab)
def L(s): return ' '.join(map(str,sorted(s)))
names=[('09-1','n-lost','N'),('09-1 fans','p-lost','P'),('09-2','n-bore','N'),('09-3','n-ctrl','N'),('09-3 fans','p-ctrl','P'),('09-4','n-bug','N'),('09-4 fans','p-bug','P'),('09-5','n-slow','N'),('09-6','n-san','N'),('09-7','n-story','N'),('09-8','n-death','N'),('09-9','n-price','N'),('09-10','n-dark','N'),('09-11','n-repeat','N'),('09-12','n-second','N'),('09-12 fans','p-second','P'),('09-13','n-borrow','N'),('09-14 up to October 2020','n-early','N'),('09-14 later','n-laterprom','N'),('09-15','n-body','N'),('09-15 fans','p-body','P'),('09-16','n-pause','N'),('09-16 fans','p-pause','P'),('08-1','p-dread','P'),('08-2','p-fr2','P'),('08-3','p-house','P'),('08-5','p-story','P'),('08-7','p-js','P'),('08-9','p-riddle','P'),('08-10','p-chap','P'),('08-12','p-joke','P'),('08-13','p-friend','P'),('08-13 stream','p-stream','P')]
n='''

## RECOUNT of the "how often" figures (2027-01-02, repair after check 3)
Method: see 12-sources.md, section 12. Point numbers are the NEW ones of 08 and 09 (renumbered on the same day). The old tallies in "TOTALS" and "NEGATIVE TOTAL" above were estimates made while reading; they are replaced by these lists. Too low before: boredom (270 -> 352), slowness (95 -> 143), sanity as a chore (40 -> 128), story (70 -> 123). Too high before: dread (615 -> 469), very frightening (565 -> 502), house (305 -> 256).
Numbers without letter: N = negative, P = positive as given.
'''+''.join('- %s: %d (%s): %s\n'%(a,len(YES[k]),c,L(YES[k])) for a,k,c in names)
open('_work/notes.md','a',encoding='utf-8').write(n)
