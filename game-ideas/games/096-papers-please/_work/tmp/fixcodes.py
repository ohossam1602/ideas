s="""417 SEMH; 418 HDSE; 419 O; 420 O; 421 MS; 422 T; 423 SMAEGC; 424 ESAVD; 425 GX; 426 SVUT; 427 MGTf; 428 Xt; 429 O; 430 GX; 431 CM; 432 TM; 433 O; 434 l; 490 TE; 491 TMA; 492 H; 493 SM; 494 XVAMEri; 495 O; 496 CXr; 497 SMTr; 498 MEAS; 499 MTA; 500 MTVC; 501 O; 502 Arg; 503 AXH; 504 GMAVS; 505 TG; 506 G; 507 M; 508 MGfb; 509 MTUSr; 510 C; 511 HEM; 512 TMDr; 513 l; 514 GMADH; 515 ASMHCEUVt; 516 ECU; 517 ATMEVD; 518 XE; 519 SMHEUD; 520 TMH; 521 SEX; 522 X; 523 t; 524 CDEMHAVUTr; 525 GDVEP; 526 O; 527 f; 528 MS; 529 XGEM; 530 CXSHMETl; 531 CGE; 532 CDEMG; 533 HMECD; 534 TMl; 535 O; 536 MVf; 537 DSEMXC; 538 SAUVMrs; 539 O; 540 l; 541 A; 542 G; 543 ASC"""
new=dict((x.split()[0],x.split()[1]) for x in s.split("; "))
p="tmp/codes-pos.txt"
L=open(p,encoding="utf-8").read().split("\n")
i=max(k for k,l in enumerate(L) if l.startswith("417 "))
L=L[:i]+[f"{k} {v}" for k,v in new.items()]
open(p,"w",encoding="utf-8").write("\n".join(L)+"\n")
print(i,len(new))
