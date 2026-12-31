# 251ひき そろう版：シロガネやまの ミュウツーの 動き（向き・コマ）：python3 t_mew2.py k3_251
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=newgame(f'{W}/{r}.gbc',f'{W}/{r}_ng.state')
givepoke(g,'CYNDAQUIL',20)
setev(g,'EVENT_BEAT_ELITE_FOUR',1)
warp(g,'SILVER_CAVE_ROOM_3',12,12); g.wait(120)
fac=[]
for i in range(40):
    g.wait(8)
    for k in range(1,13):
        o=g.peek(0xd1f0+k*0x28,0x12)
        if o[0]==0x34: fac.append((o[0xb],o[0xd])); break
print(r,'mewtwo facing',fac)
g.shot(f'{W}/o/mew2_{r}.png')
