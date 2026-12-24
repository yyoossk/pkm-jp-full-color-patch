import sys, os; sys.argv=[sys.argv[0],sys.argv[1],'none']
exec(open('k4.py').read().split("if test=='icefire':")[0])
set_party(g,[mon(PK['PIKACHU'],20,30,50,[MV['GROWL']],[30],stats=(40,30,60,40),status=0x40)])
wild_battle(g,PK['RATTATA'],5); g.poke(W['wEnemyMonStatus'],0x08)
g.press('A',4,30); g.press('B',4,40); g.shot('out/hud.png'); g.close()
