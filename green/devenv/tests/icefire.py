from lib import *
k=sys.argv[1]
g=start(k)
set_party(g,[mon(0x54,30,90,90,[0x3a],[10],(60,60,60,80))])  # れいとうビーム
g.poke(wCurOpponent,0xc8+1); g.poke(wTrainerNo,1)
for i in range(100):
    if g.peek(wIsInBattle)[0]: break
    g.wait(10)
to_menu(g)
g.pokes(wEnemyMonType,[0x14,0x14])  # ほのお
g.pokes(wEnemyMonHP,[0,200])
ims=[]
g.press('A',4,40); ims.append(shotim(g)); g.press('A',4,60)
for i in range(14): g.press('A',4,30); ims.append(shotim(g))
sheet(ims[:16],f'st/icefire_{k}_{tag()}.png'); g.close()
