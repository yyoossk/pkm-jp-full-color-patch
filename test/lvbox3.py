import sys, os; rk=sys.argv[1]; sys.argv=[sys.argv[0],rk,'none']
exec(open('k4.py').read().split("if test=='icefire':")[0])
set_party(g,[mon(PK['PIKACHU'],20,30,50,[MV['TACKLE']],[30],stats=(80,30,60,40),status=0x40,exp=9200)])
trainer_battle(g,0xCA,1); g.pokes(W['wEnemyMonHP'],[0,1]); g.pokes(W['wEnemyMonMoves'],[MV['SPLASH'],0,0,0]); g.poke(W['wEnemySelectedMove'],MV['SPLASH'])
g.poke(W['wBattleMonStatus'],0x08)  # どく（まひだと動けないことがある）
g.press('A',4,30); g.press('A',4,60)
for i in range(14):
    g.press('A',4,8)
    for j in range(4): g.wait(8); sh()
    if len(ims)>2 and ims[-1].getpixel((120,40))!=ims[-2].getpixel((120,40)) and 0: pass
    if not g.peek(W['wIsInBattle'])[0]: break
g.close(); sheet(ims,'out/lvbox3_%s.png'%rk)
