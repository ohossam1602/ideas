import re,urllib.parse
G='/home/claude/run/game-ideas/games/090-the-long-dark/'
P=G+'_work/pages/'
B='https://steamcommunity.com/app/305620/discussions'
groups=[
('Official pages of the studio',[
('https://www.thelongdark.com/?p=3842','Page of WINTERMUTE: the five episodes in the studio\'s words (05)'),
('https://thelongdark.com/expansion/','Contents of the six parts of *Tales from the Far Territory* (02, 03)'),
('https://www.thelongdark.com/news/dev-diary-october-2024/','Plans for Episode Five (05)'),
('https://www.thelongdark.com/news/dev-diary-march-2026/','Length and shape of Episode Five (02, 05)'),
('https://www.thelongdark.com/?p=1194','Post *Rugged Sentinel*, quartering a deer in 60 minutes (01)'),
('https://hinterland.com/creations/music-for-the-long-dark-volume-one','Pieces and length of the first album (06)'),
('https://hinterlandforums.com/forums/topic/15599-wolf-stalking-from-100-150-yards-away-new-scent-mechanic','Players on smell and distance of wolves, June 2017 (01)'),
('https://hinterlandforums.com/forums/topic/8329-unrealistic-rest-caloric-requirements/','Players on calories at rest, December 2015 (01)'),
]),
('Wikis, tables and guides',[
('https://en.namu.wiki/w/더 롱 다크','Korean wiki, main page: regions, platforms, requirements'),
('https://en.namu.wiki/w/더 롱 다크/동물','Animals: yields, bleeding times, cougar (01, 02)'),
('https://en.namu.wiki/w/더 롱 다크/도전 모드','Challenges (02)'),
('https://en.namu.wiki/w/더 롱 다크/수집품','Collectibles (02)'),
('https://en.namu.wiki/w/더 롱 다크/난이도와 공략','Levels, cold with time, wear (01)'),
('https://en.namu.wiki/w/더 롱 다크/시설 및 가구','Beds, fires, storage, benches (01, 02)'),
('https://en.namu.wiki/w/더 롱 다크/아이템','Things (02)'),
('https://en.namu.wiki/w/더 롱 다크/상인','Trader: trust and all swaps (02)'),
('https://en.namu.wiki/w/더 롱 다크/상태 이상','Needs, Condition, afflictions (01)'),
('https://wikiwiki.jp/tld-jp/Tips','Japanese wiki: clock, saving (01); read together with its page FAQ'),
('https://wikiwiki.jp/tld-jp/FAQ','What comes back, saving (01)'),
('https://wikiwiki.jp/tld-jp/初心者ガイド','Beginner\'s page: signs, needs, cooking (01, 07)'),
('https://wikiwiki.jp/tld-jp/さらなるヒント','Load, smell, wind, sign for shelter (01, 07)'),
('https://wikiwiki.jp/tld-jp/難易度','The five levels in numbers (01)'),
('https://wikiwiki.jp/tld-jp/病気・怪我','Afflictions, Cheat Death (01)'),
('https://wikiwiki.jp/tld-jp/着火剤','Fire: chances, fuel (01)'),
('https://wikiwiki.jp/tld-jp/狩猟','Hunting (01)'),
('https://wikiwiki.jp/tld-jp/スキル','Skills (02)'),
('https://wikiwiki.jp/tld-jp/クラフト','Where things are made, curing times (02)'),
('https://wikiwiki.jp/tld-jp/道具（アイテム）','Tools (01, 02)'),
('https://wikiwiki.jp/tld-jp/飲み物と食べ物（アイテム）','Food, thirst, stimulants (01, 02)'),
('https://wikiwiki.jp/tld-jp/侵入者攻略','Interloper: the hard first days (01, 03)'),
('https://wikiwiki.jp/tld-jp/チャレンジ','Challenges with hardness (02)'),
('https://wikiwiki.jp/tld-jp/実績','Achievements (02)'),
('https://wikiwiki.jp/tld-jp/Tales from the Far Territory','The three tales, cougar (01, 02, 05)'),
('https://wikiwiki.jp/tld-jp/EP1','Episode One, tasks and story (02, 05)'),
('https://wikiwiki.jp/tld-jp/EP2','Episode Two'),
('https://wikiwiki.jp/tld-jp/EP3','Episode Three'),
('https://wikiwiki.jp/tld-jp/EP4','Episode Four'),
('https://wikiwiki.jp/tld-jp/EP5','Episode Five; read twice, for tasks and for the story'),
('https://bloxodes.com/wiki/the-long-dark/regions','Regions and their neighbours (02)'),
('https://bloxodes.com/wiki/the-long-dark/clothing','Clothes, first half (02)'),
('https://bloxodes.com/wiki/the-long-dark/clothing/page/2','Clothes, second half (02)'),
('https://bloxodes.com/wiki/the-long-dark/food-drink','Food and drink, with /page/2 (02)'),
('https://bloxodes.com/wiki/the-long-dark/tools-weapons','Tools and weapons, with /page/2 (02)'),
('https://bloxodes.com/wiki/the-long-dark/crafting-recipes','Recipes, with /page/2 (02)'),
('https://bloxodes.com/wiki/the-long-dark/wildlife','Animals (01, 02)'),
('https://www.pcgamingwiki.com/wiki/The_Long_Dark','Options, saves, key change, purchases (03, 07)'),
('https://wikiwand.com/en/articles/The_Long_Dark','The Wikipedia article, state before Episode Five: people, sales, awards (00, 03)'),
('https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TheLongDark','Rules (01) and story (05); read twice'),
('https://thegamerhq.com/2020/03/21/custom-settings-the-long-dark/','Table of the own rules, March 2020 (01)'),
('https://www.thegamer.com/the-long-dark-difference-feats-challenges/','Feats and challenges (02)'),
('https://magicgameworld.com/?p=8349','Afflictions (01)'),
('https://gameplay.tips/guides/5335-the-long-dark.html','Needs, light, rules in numbers (01)'),
('https://gameaccess.info/controls-walkthroughthe-long-dark/','Pad controls (07)'),
('https://www.yekbot.com/the-long-dark-guide-for-an-average-survival/','A player\'s guide of about 2018 (01, 02)'),
('https://www.gametruth.com/guides/the-long-dark-trader-radio-deliveries/','Trader\'s radios and days (02)'),
('https://www.cheatbook.de/files/the-long-dark.htm','Needs in numbers; playing times of howlongtobeat (00, 01, 03)'),
('https://vgtimes.ru/guides/109893-prohozhdenie-the-long-dark-epizody-1-5-vse-zagadki-klyuchi-i-tayniki.html','Russian guide to the episodes: keys, caches (02, 05)'),
('https://landofgames.ru/articles/walkthroughs/3725-prohozhdenie-the-long-dark.html','Russian guide to the first version of Episodes One and Two (05)'),
('https://truesteamachievements.com/a3018995/goods-and-services-achievement','How trust with the trader rises (02)'),
('https://www.whisperofthehouse.com/the-long-dark-iron-road','Iron Road (02, 05)'),
('https://www.theclick.gg/the-long-dark-iron-road-dlc/','Iron Road (02, 05)'),
('https://bloxodes.com/articles/the-long-dark-december-2026-update','Update of December 2026, plans for 2027 (02, 03)'),
('https://bloxodes.com/articles/blackfrost-long-dark-2-first-gameplay-details','First film of the sequel in play (10)'),
]),
('Players outside the Steam reviews',[
(B+'/16/599638390296650381','Thread on the trader (02)'),
(B+'/16/4633737175312177652','Thread on Wyatt: brother, bunkers (05)'),
(B+'/0/1636416951455360116','Thread on starving on purpose, January 2019 (01)'),
(B+'/0/2605804632888066036','Thread on calories, August 2019 (01)'),
(B+'/0/1741105805752578692','Thread on own rules, April 2019 (01)'),
(B+'/13/3200367934451793979','Thread on the end of Episode Four (05)'),
('https://www.dogdrip.net/360264254','Korean diary of one player, Episode One (05)'),
('https://www.dogdrip.net/368486210','the same, Episode Three (05)'),
('https://www.dogdrip.net/369158500','the same, end of Two and begin of Four (05)'),
('https://www.dogdrip.net/370657460','the same, end of Four (05)'),
('https://dtf.ru/games/5053161-final-the-long-dark-razacharovanie','A Russian player\'s article against Episode Five (05)'),
]),
('Press: reviews and scores',[
('https://www.pcgamer.com/the-long-dark-review/','Review, 85 of 100 (06, 08, 09)'),
('https://gameinformer.com/games/the_long_dark/b/playstation4/archive/2017/08/14/game-informer-review-the-long-dark','Review, 7.25 of 10 (08, 09)'),
('https://gamespot.com/reviews/the-long-dark-review/1900-6416734/','Review; score 6 of 10 taken from OpenCritic (04, 08, 09)'),
('https://destructoid.com/?p=203905','Review, 7.5 of 10 (06, 08, 09)'),
('https://www.cubed3.com/games/reviews/nintendo-switch/the-long-dark','Review of the Switch version, 5 of 10 (04, 08, 09)'),
('https://www.gameindustry.com/?p=173925','Review of Episode Five, 4.5 of 5; its story (05, 08, 09)'),
('https://ixbt.games/en/reviews/2026/05/05/dlia-tekh-kto-ustal-ot-beskonechnykh-vyzhivalok-obzor-the-long-dark-wintermute.html','Review of the whole story (05, 08, 09)'),
('https://opencritic.com/game/4403/the-long-dark','Average 77, eight reviews (08, 09)'),
('https://opencritic.com/game/4403/-/reviews?page=2','Twenty more reviews with score and date (08, 09)'),
('https://legacy.prod.metacritic.com/game/pc/the-long-dark/critic-reviews','Metascore 77, extracts (08, 09)'),
]),
('Press: talks, reports, making',[
('https://gameranx.com/features/id/17315/article/the-long-dark-interview-with-hinterland-games-raphael-van-lierop/','Interview, 10 September 2013: team, look (04, 06)'),
('https://gamedeveloper.com/business/inspiration-in-isolation-i-the-long-dark-i-takes-on-a-different-kind-of-survival-fiction','Report, 17 September 2013'),
('https://www.pcgamer.com/the-long-dark-a-new-post-disaster-survival-sim-launches-kickstarter-project','Report, 2013 (04)'),
('https://www.dualshockers.com/dave-chan-on-audio-in-the-long-dark-it-exists-to-reinforce-all-other-aspects-of-the-game/','The first audio director, 26 September 2013 (06)'),
('https://www.pcgamer.com/the-long-dark-interview-with-raphael-van-lierop','Interview, October 2013'),
('https://www.pcgamer.com/the-long-darks-creative-director-explains-why-it-doesnt-need-zombies','Interview, 18 April 2014 (04)'),
('https://www.gamesradar.com/hinterland-aims-reinvigorate-survival-genre-long-darks-painterly-canadian-wilderness','Edge, 16 March 2015: look and models (04)'),
('https://www.pcgamer.com/creating-a-killer-wilderness-in-the-long-dark','Making of, 19 February 2016 (04, 06)'),
('https://www.pcgamer.com/creating-a-killer-wilderness-in-the-long-dark/2','its second page (04)'),
('https://pcgamer.com/why-i-love-the-beautiful-isolation-of-the-long-dark','Essay, 18 May 2016 (04, 05)'),
('https://www.vice.com/en/article/the-long-dark-is-a-video-game-where-the-main-character-is-the-wilderness','Report with the director\'s answers, 27 October 2017 (04, 06, 08)'),
('https://www.npr.org/sections/alltechconsidered/2018/05/27/614097121/reading-the-game-the-long-dark','Essay, 27 May 2018 (05, 06, 08)'),
('https://www.creativebloq.com/how-to/how-to-create-stylised-game-artwork','The studio\'s painting lesson, ImagineFX 157 (04)'),
('https://blog.playstation.com/?p=217753','The studio on Episode Three, 18 October 2019 (05)'),
('https://kotaku.com/inside-the-long-dark-1840052958','Report from the studio, 27 November 2019 (06)'),
('https://www.pcgamesn.com/the-long-dark/update-visuals','Picture options of May 2025 (04)'),
('https://www.mobygames.com/game/82832/the-long-dark/credits/','Credits of version 1.0 (04, 05, 06)'),
('https://www.sonicmayhem.com/new-page-1-2','The composer\'s own words (06)'),
('https://www.gamerreverie.com/2021/01/soundtrack-saturday-long-dark.html','How single pieces sound (06)'),
('https://cmf-fmc.ca/?p=69718','Canada Media Fund on the Kickstarter (03)'),
]),
('Other games (10)',[
('https://handwiki.org/wiki/Software:Green_Hell_(video_game)','*Green Hell*'),
('https://en.wikipedia.org/wiki/Subnautica','*Subnautica*'),
('https://en.wikipedia.org/wiki/Kona_(video_game)','*Kona*'),
('https://en.wikipedia.org/wiki/Don%27t_Starve','*Don\'t Starve*, rules'),
('https://legacy.prod.metacritic.com/game/pc/dont-starve/critic-reviews','*Don\'t Starve*, critics'),
('https://legacy.prod.metacritic.com/game/pc/frostpunk/critic-reviews','*Frostpunk*, critics'),
('https://opencritic.com/game/6029/forest','*The Forest*, critics'),
('https://opencritic.com/game/4368/impact-winter/reviews?order=asc','*Impact Winter*, critics'),
('https://opencritic.com/game/16369/winter-survival/reviews','*Winter Survival*, critics'),
('https://opencritic.com/game/19527/winter-burrow/reviews','*Winter Burrow*, critics'),
]),
]
# every saved address must be in the list
raw=[]
import os
for f in sorted(os.listdir(P)):
    for l in open(P+f):
        if l.startswith('ADDRESS'): raw.append((f,l[8:].strip()))
listed=[u for _,g in groups for u,_ in g]
def norm(u): return urllib.parse.unquote(u).replace('%20',' ').strip().rstrip('/')
L=set(map(norm,listed)); miss=[]
for f,l in raw:
    us=re.findall(r'https?://.*?(?= ;| and |$| \()',l)
    for u in us:
        if norm(u) not in L: miss.append((f,u))
print('listed',len(listed),len(L),'missing',miss)
def link(u): return u.replace(' ','%20')
t=''
for h,g in groups:
    t+=f'### {h}\n\n| Address | What came from it |\n|---|---|\n'+''.join(f'| {link(u)} | {d} |\n' for u,d in g)+'\n'
head=open(G+'_work/tmp/w2/12head.md').read(); tail=open(G+'_work/tmp/w2/12tail.md').read()
open(G+'12-sources.md','w').write(head.replace('{N}',str(len(L))).strip()+'\n\n'+t+tail.strip()+'\n')
