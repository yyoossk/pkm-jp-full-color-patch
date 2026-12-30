# もらえる ポケモンを 手持ちが いっぱいでも ボックスへ（Ver.1.8.0）の 確かめ：手持ち 6匹（NP=5 で 5匹）で それぞれの 人に 話す
#   python3 t_gift.py k2 eevee|gprize|cprize|tyrogue|shuckle [full]（full ＝ ボックスも 30匹）
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]; which=sys.argv[2]; boxfull=len(sys.argv)>3 and sys.argv[3]=='full'
g=newgame(f'{W}/{r}.gbc',f'{W}/{r}_ng.state')
def sram(a,n):
    g.poke(0,0x0a); g.poke(0x4000,1); v=g.peek(a,n); g.poke(0,0); return v
def sramw(a,v):
    g.poke(0,0x0a); g.poke(0x4000,1); g.poke(a,v); g.poke(0,0)
import os
for m in ['CYNDAQUIL','PIDGEY','RATTATA','SENTRET','HOOTHOOT','ZUBAT'][:int(os.environ.get('NP','6'))]: givepoke(g,m,10)
script(g,[0x1f,54,1,0x90]); g.wait(60)           # コインケース
g.poke(0xd56d,0x27); g.poke(0xd56e,0x0f)          # 9999 枚
setev(g,'EVENT_MET_BILL',0); setev(g,'EVENT_BEAT_BLACKBELT_KIYO',1)
if boxfull: sramw(0xad10,30)
pos={'eevee':('BILLS_FAMILYS_HOUSE',3,3,'L'),'gprize':('GOLDENROD_GAME_CORNER',18,3,'U'),
     'cprize':('CELADON_GAME_CORNER_PRIZE_ROOM',4,2,'U'),'tyrogue':('MOUNT_MORTAR_B1F',13,5,'U'),
     'shuckle':('MANIAS_HOUSE',2,5,'U')}
mp,x,y,d=pos[which]
warp(g,mp,x,y); g.wait(60)
print(r,which,'party',g.peek(0xd9e8,1),'box',sram(0xad10,2),'coins',g.peek(0xd56d,2))
g.press(d,2,20)
ps=[]
for i in range(40):
    g.press('A',4,30)
    ps.append(g.shot(f'{W}/o/g_{r}_{which}{"_full" if boxfull else ""}_{i}.png'))
print(r,which,'party',g.peek(0xd9e8,1),'box',sram(0xad10,2),'coins',g.peek(0xd56d,2))
b=sram(0xad30,0x20); print(r,which,'boxmon1',[hex(v) for v in b[:8]],'id',hex(b[6]),hex(b[7]))
print(r,which,'nick',[hex(v) for v in sram(0xad10+1+31+32*30+6*30,6)],'ot',[hex(v) for v in sram(0xad10+1+31+32*30,6)])
sheet(ps[9:14],f'{W}/o/g_{r}_{which}{"_full" if boxfull else ""}.png',cols=6)
