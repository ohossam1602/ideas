P="/usr/bin/python3 -I /home/user/gmwork/games/046-bramble-the-mountain-king/_work/tmp/ctx046.py"
echo "== narrated languages / voice"; $P "(swedish|norwegian|native)[^.]{0,40}(voice|narrat|audio|dub|language)|(voice|narrat|audio|dub)[^.]{0,40}(swedish|norwegian)" 100 | cut -c1-320 | head -14
echo "== book village"; $P "(книг|Buch|Bücher|libro|livre|livro|书|本)[^.。]{0,60}(деревн|Dorf|pueblo|village|村|чум|Pest|瘟疫)" 120 | cut -c1-360 | head -12
echo "== ps5 xbox perf"; $P "ps5|playstation|xbox|switch" 90 | cut -c1-280 | head -30
echo "== photo/ending"; $P "after (the )?credits|post-?credit|epilogue|эпилог|尾声|エピローグ" 110 | cut -c1-330 | head -14
echo "== jump button pad"; $P "(кнопк|button|ボタン|键)[^.。]{0,40}(jump|прыж|ジャンプ|跳)|(jump|прыж|ジャンプ|跳)[^.。]{0,25}(button|кнопк|ボタン|键)" 80 | cut -c1-300 | head -14
echo "== stopped stats"; $P "Tuva|Тув[аы]|图瓦" 100 | cut -c1-320 | head -20
