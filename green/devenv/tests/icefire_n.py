from lib import *
k=sys.argv[1]
g=start(k)
set_party(g,[mon(0x54,30,90,90,[0x3a],[10],(60,60,60,80))]); set_nick(g,0,'ピカチュウ')
g.poke(wCurOpponent,0xc8+1); g.poke(wTrainerNo,1)
for i in range(100):
    if g.peek(wIsInBattle)[0]: break
    g.wait(10)
to_menu(g)
g.pokes(wEnemyMonType,[0x14,0x14])  # ほのお
g.pokes(wEnemyMonHP,g.peek(wEnemyMonMaxHP,2)); g.pokes(0xcfdb,[0,99]); g.pokes(wEnemyMonHP,[0,99])
ims=[]
g.press('A',4,40); ims.append(shotim(g)); g.press('A',4,60)
for i in range(22): g.press('A',4,30); ims.append(shotim(g))
sheet(ims[:24],f'st/icefiren_{k}_{tag()}.png'); g.close()
