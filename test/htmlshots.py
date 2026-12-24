import sys, os; rk='full_kin'; sys.argv=[sys.argv[0],rk,'none']
exec(open('k4.py').read().split("if test=='icefire':")[0])
def nick(i,s):
    b=(enc(s)+[0x50]*6)[:6]; g.pokes(W['wPartyMonNicks']+6*i,b)
# (a) こんらんを なんでもなおしで
set_party(g,[mon(PK['PIKACHU'],20,30,50,[MV['GROWL']],[30],stats=(40,30,60,40))]); nick(0,'ピカチュウ')
g.pokes(W['wNumBagItems'],[1,IT['FULL_HEAL'],5,0xff])
wild_battle(g,PK['RATTATA'],5)
g.poke(W['wPlayerBattleStatus1'],g.peek(W['wPlayerBattleStatus1'])[0]|0x80); g.poke(W['wPlayerConfusedCounter'],4)
g.pokes(W['wEnemyMonMoves'],[MV['SPLASH'],0,0,0]); g.poke(W['wEnemySelectedMove'],MV['SPLASH'])
g.press('R',4,20); g.press('A',4,50); g.press('A',4,50); g.press('A',4,90); g.shot('out/h_conf.png')
g.close()
g=GR(rom(k),state=f'st/{k}.st'); g.wait(10); g.poke(W['wObtainedBadges'],0xFF)
mk=lambda sp,lv,ex: mon(PK[sp],lv,60,60,[MV['TACKLE']],[30],stats=(60,60,60,60),exp=ex)
set_party(g,[mk('PIKACHU',20,8000),mk('RATTATA',10,1000),mk('PIDGEY',10,1330)]); nick(0,'ピカチュウ'); nick(1,'コラッタ'); nick(2,'ポッポ')
g.pokes(W['wNumBagItems'],[1,IT['EXP_ALL'],1,0xff])
wild_battle(g,PK['RATTATA'],30); g.pokes(W['wEnemyMonHP'],[0,1])
g.press('A',4,30); g.press('A',4,60)
for i in range(40):
    g.press('A',4,50)
    if has(g,'たちは'): g.wait(60); g.shot('out/h_expall.png'); break
g.close()
