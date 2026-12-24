# 道具で状態異常・こんらんを治したときの すばやさ と こんらん（3・4）
import sys,os
from lib import *
k,case=sys.argv[1],sys.argv[2]
PAR,CONF=0x40,0x80
IT={'PARLYZ_HEAL':0x0f,'FULL_RESTORE':0x10,'FULL_HEAL':0x34}
items={'a':('PARLYZ_HEAL',30,PAR,0),'b':('FULL_RESTORE',30,PAR,0),'c':('FULL_HEAL',30,0,1),
       'd':('FULL_RESTORE',50,0,1),'e':('FULL_HEAL',30,PAR,1),'f':('PARLYZ_HEAL',30,0,0)}
it,hp,st,conf=items[case]
g=start(k,False)
set_party(g,[mon(0x54,20,hp,50,[0x2d],[30],(40,30,60,40),st)])
g.pokes(wNumBagItems,[1,IT[it],5,0xff]); set_nick(g,0,'ピカチュウ')
g.poke(wObtainedBadges,1<<4)
trainer_battle(g,1)
g.poke(wBattleMonStatus,st)
g.poke(0xcd1c,8)
g.pokes(0xcd16,[0,60])
sp=60*3//2; sp+=sp//8
g.pokes(0xd010,[0,(sp//4) if st&PAR else sp])
if conf:
    g.poke(wPlayerBattleStatus1,g.peek(wPlayerBattleStatus1)[0]|CONF); g.poke(0xd06a,4)
before=g.peek(0xd010,2)
ims=[shotim(g)]
g.press('R',4,20); g.press('A',4,50); ims.append(shotim(g)); g.press('A',4,50); ims.append(shotim(g)); g.press('A',4,80); ims.append(shotim(g))
for i in range(4): g.press('B',4,40); ims.append(shotim(g))
spd=g.peek(0xd010,2); n=g.peek(wNumBagItems+2)[0] if g.peek(wNumBagItems)[0] else 0
tag='prev' if os.environ.get('ROMDIR') else 'new'
sheet(ims,f'st/medn_{k}_{case}_{tag}.png')
print(k,case,it,tag,'speed',before[1],'->',spd[0]*256+spd[1],'status',hex(g.peek(wBattleMonStatus)[0]),'confused',g.peek(wPlayerBattleStatus1)[0]>>7&1,'left',n)
g.close()
