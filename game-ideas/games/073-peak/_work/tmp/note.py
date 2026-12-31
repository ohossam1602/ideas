B='/home/claude/gmwork/games/073-peak/_work/notes.md'; s=open(B).read()
a='17 more names or conditions came from news and reviews; 21 badges are not found.'; assert s.count(a)==1
s=s.replace(a,'18 more names came from news, reviews and one web title, so 20 names are not found; six conditions without a name.')
a='## Review notes neg 1-2'; assert s.count(a)==1
new='''## First repair, 31 December 2026
- All 12 gaps of `checks/073-1.md` looked up and mended; the 26 rows put in with fixes.py. New: 09 point 14 (Alpine storm), so the old points 14 to 21 are now 15 to 22, also in 11; 11 improvements 21 and 22; condors, limit of four, Scoutmaster among the smaller points.
- All 100 news posts read again in full (as far as saved).
- Still not found: names of the keys for crouch, point, emotes and talk; Ascent 1; sprint key by name; fourth amulet; effect of Ambition; how the hidden climb opens; whether the fog rises in the Gloom.

### Second hand count (wide lists in `_work/word-lists-repair.tsv`; N numbers that fit)
- 5 choice of map (18): 176 280 288 321 345 432 439 487 491 510 518 530 548 586 751 977 1009 1057
- 6 hunger, loot (44): 22 33 46 49 94 98 99 106 180 202 207 227 242 267 402 448 484 488 549 575 595 632 681 748 762 765 781 783 827 843 851 852 867 871 901 902 965 1002 1019 1062 1067 1076 1081 1087
- 8 watching while dead (22): 86 106 140 167 208 261 274 279 345 428 458 461 508 511 563 608 631 726 915 924 1020 1039
- 9 climbing, falls (57): 7 30 33 39 49 72 99 106 123 134 186 207 230 246 261 265 273 274 320 324 330 331 374 432 439 461 490 526 537 549 553 575 623 628 631 649 660 672 695 696 733 760 791 794 799 814 954 977 991 997 1013 1015 1023 1032 1047 1054 1079
- 10 hurt and useless (24): 1 207 229 255 279 371 484 488 501 508 553 595 608 631 703 765 935 965 1019 1047 1062 1069 1076 1081
- 14 Alpine (22): 33 99 106 202 207 223 257 291 484 490 659 720 733 779 809 814 852 895 905 907 934 1077 (733 is about footing, 207 and 659 name the storm only in passing)
- 15 no strangers (22): 19 62 166 192 244 327 426 493 500 519 592 688 707 711 730 776 789 809 913 921 1017 1094
- 16 alone (38): 7 94 115 122 180 195 214 251 310 341 345 365 401 421 426 428 452 493 508 510 519 537 587 596 702 711 744 767 785 809 996 1042 1065 1073 1088 1091 1094 1098
- 17 Gloom (16): 287 498 771 829 830 833 834 841 843 851 852 862 905 907 938 991
- 18 fog (18): 3 6 89 123 150 227 340 345 365 367 457 484 491 537 557 784 850 911; waiting for weather (10): 33 89 99 106 227 265 291 977 1067 1072
- 19 unexplained (29): 35 40 107 115 167 371 448 511 533 537 541 583 595 608 619 647 715 733 742 752 770 794 795 931 949 951 954 1069 1079
- 20 hat (19): 71 116 117 126 136 138 147 148 149 151 152 172 210 212 243 399 426 429 630; contract (14): 47 55 58 59 60 64 314 315 316 317 321 328 339 426
- 21 size (13): 968 969 978 979 980 986 987 993 1010 1012 1060 1079 1093
- 22 sick (6): 46 595 703 794 957 1090; good: P108 P230 P255 P287 P348 P515 P522 P985 P1031
- pause (10): 89 186 227 276 414 463 521 588 606 1023; condors (6): 678 934 975 1021 1053 1067; four players (4): 384 432 449 658; Scoutmaster (5): 143 235 546 550 761
- 08-17 ghosts of friends (16): P10 P22 P32 P47 P92 P144 P289 P298 P303 P380 P435 P459 P659 P1012 P1081 P1092

'''
s=s.replace(a,new+a); open(B,'w').write(s)
