P="/usr/bin/python3 -I /home/user/gmwork/games/046-bramble-the-mountain-king/_work/tmp/ctx046.py"
echo "== brightness"; $P "bright(ness|en)|gamma|яркост|亮度|Helligkeit|brillo|明るさ|밝기|luminosit|brilho" 110 | cut -c1-330 | grep -v -i "brightly\|bright color\|brightens" | head -50
echo "== fps deck"; $P "\b\d\d ?-?\d?\d? ?fps|\bfps\b|кадр" 90 | cut -c1-300 | head -40
echo "== moose/elk"; $P "moose|\belk\b|лос[ья]|驼鹿|麋鹿|ヘラジカ" 120 | cut -c1-330 | head
echo "== easter egg names"; $P "witcher|ведьмак|Zelda|Pippi|Astrid Lindgren|Elsa Beskow|IKEA" 110 | cut -c1-320 | head -20
echo "== mylings"; $P "myling|unbaptized|майлинг" 130 | cut -c1-400 | head
