import sys, os
from PIL import Image
base = sys.argv[1]
spots = {
 '069-stripes-in-walled-garden.jpg': {'uncut grass':(60,650,360,760),'light stripe':(1100,600,1210,900),'dark stripe':(560,900,740,1000),'sky':(700,30,1000,120),'garden wall':(320,555,780,590),'gravel':(1450,590,1750,650),'SCAG orange':(720,690,760,705)},
 '060-last-island-of-tall-grass.jpg': {'uncut island':(700,430,1100,560),'cut lawn right':(1300,600,1800,780),'cut lawn left':(60,500,420,780),'haze sky':(480,40,900,110),'shadow at foot':(960,690,1060,740)},
 '070-stripe-guide-from-above.jpg': {'mint arrow (cut)':(440,560,560,690),'plain cut':(700,300,860,430),'uncut dark':(960,330,1010,400)},
 '082-contract-sheet.jpg': {'button yellow':(100,552,500,580),'panel black':(700,500,1000,530)},
 '089-hq-screen-upgrade-running.jpg': {'tab yellow':(455,6,480,120),'menu background':(700,160,1000,300),'dark top bar':(100,90,300,120),'tile black':(530,870,780,980)},
 '005-westwell-castle-formal-garden.jpg': {'castle stone':(850,460,1040,560),'path gravel':(900,850,1100,930),'clipped hedge lit':(1200,600,1290,760),'sky':(300,60,650,160)},
 '039-heritage-park-giant-cog.jpg': {'Patterson teal':(1480,850,1660,890),'red brick':(100,700,700,740),'2025 grass light':(300,960,900,1040),'2025 sky':(900,40,1300,200),'cog iron':(420,560,480,620)},
 '040-heritage-park-bandstand.jpg': {'2025 cut lawn':(700,850,1200,1000),'2025 uncut':(1650,700,1880,900),'path':(420,700,760,760)},
 '001-key-art-three-mowers.jpg': {},
 '002-thatched-cottage-stiga.jpg': {},
 '018-last-hq-moderna-estate.jpg': {'brand green':(820,570,880,660),'grey cladding':(480,440,760,480),'brick path':(700,900,860,960)},
 '075-rain-loading-onto-trailer.jpg': {'rain sky/fog':(1600,150,1900,230),'wet gravel':(150,650,500,900),'rain lawn':(1050,370,1250,400)},
 '073-engine-overload-warning-switch.jpg': {},
 '023-royal-stones-pc.jpg': {},
 '024-royal-stones-switch.jpg': {},
}
for n, regs in spots.items():
    im = Image.open(os.path.join(base, n)).convert('RGB')
    print(n, im.size)
    for k, b in regs.items():
        c = im.crop(b); px = sorted(c.getdata(), key=lambda p: sum(p)); m = px[len(px)//2]
        a = tuple(sum(p[i] for p in px)//len(px) for i in range(3))
        print(f"   {k:20} median #{m[0]:02X}{m[1]:02X}{m[2]:02X}  mean #{a[0]:02X}{a[1]:02X}{a[2]:02X}")
