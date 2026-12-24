# 状態異常のままレベルが上がったときの 能力値の箱（7）
import sys,os
from lib import *
k=sys.argv[1]; st=int(sys.argv[2],16) if len(sys.argv)>2 else 0x40
g=start(k,False)
m=mon(0x54,10,30,30,[0x21],[30],(20,20,20,20),st)
e=11**3-1; m[0x0e]=e>>16; m[0x0f]=(e>>8)&255; m[0x10]=e&255
set_party(g,[m])
trainer_battle(g,1)
g.poke(wBattleMonStatus,st)
ims=[]
g.pokes(wEnemyMonHP,[0,1])
g.press('A',4,40); g.press('A',4,60)
for i in range(90):
    if g.peek(wIsInBattle)[0] and g.peek(wEnemyMonHP,2)[1]>1: g.pokes(wEnemyMonHP,[0,1])
    g.press('A',4,16)
    t=bytes(g.peek(0xc3a0,360))
    if bytes([0xba,0xb3]) in t[40:200]: ims.append(shotim(g))
    if not g.peek(wIsInBattle)[0]: break
tag='prev' if os.environ.get('ROMDIR') else 'new'
ims=ims[:8]+[shotim(g)]; sheet(ims,f'st/lv_{k}_{tag}.png'); g.close()
