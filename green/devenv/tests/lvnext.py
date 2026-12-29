# レベルが 上がった あと、相手が 次に 出す ポケモンが 手持ちの 表どおりか（能力値の 箱も 出るか）
from lib import *
k=sys.argv[1]; opp=int(os.environ.get('OPP','0xdd'),16); st=int(os.environ.get('ST','0'),16)
g=start(k)
LV=int(os.environ.get('LV','20'))
m=mon(0x54,LV,90,90,[0x21],[30],(80,60,90,80),st)
e=(LV+1)**3-1; m[0x0e]=e>>16; m[0x0f]=(e>>8)&255; m[0x10]=e&255
set_party(g,[m]); set_nick(g,0,'ピカチュウ')
g.poke(wTrainerNo,1); g.poke(wCurOpponent,opp)
for i in range(100):
    if g.peek(wIsInBattle)[0]: break
    g.wait(10)
to_menu(g)
party=g.peek(wEnemyPartyCount,4)
box=False; nxt=None; ims=[]
g.pokes(wEnemyMonHP,[0,1]); g.press('A',4,30); g.press('A',4,60)
for i in range(120):
    t=bytes(g.peek(0xc3a0,360))
    if bytes([0xba,0xb3]) in t[40:200]: box=True; ims.append(shotim(g))
    if g.peek(wEnemyMonPartyPos)[0]==1 and g.peek(wEnemyMonHP,2)!=[0,0]:
        nxt=g.peek(0xcfcc)[0]; break
    if menu_up(g) and g.peek(wEnemyMonHP,2)!=[0,0]:
        g.pokes(wEnemyMonHP,[0,1]); g.press('A',4,30); g.press('A',4,60); continue
    g.press('A',4,20)
ims.append(shotim(g))
ok = party[0]>=2 and nxt==party[2]
print(k,tag(),f'opp {opp:02x} party',party,'next',nxt,'box',box,'ok' if ok else 'BAD', g.pc())
sheet(ims[:8],f'st/lvnext_{k}_{opp:02x}_{tag()}.png')
g.close()
