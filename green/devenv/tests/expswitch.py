# A（先頭）で C と 戦う → B に 入れかえ → 相手が C→D→C と 入れかえる → B が C を たおす → A の 経験値
from lib import *
k=sys.argv[1]
g=start(k)
g.wait(int(os.environ.get('DELAY','0')))
def mk(moves,pps,stats,lv=50):
    m=mon(0x54,lv,300,300,moves,pps,stats); e=125000; m[0x0e]=e>>16; m[0x0f]=(e>>8)&255; m[0x10]=e&255; return m
A=mk([0x96],[30],(40,200,10,40)); B=mk([0x96,0x81],[30,30],(150,200,10,150))
set_party(g,[A,B])
g.poke(wTrainerNo,1); g.poke(wCurOpponent,0xc8+0x15)
for i in range(100):
    if g.peek(wIsInBattle)[0]: break
    g.wait(10)
to_menu(g)
print('enemy count',g.peek(wEnemyPartyCount)[0],'class',g.peek(wTrainerClass)[0])
g.press('D',4,20); g.press('A',4,60); g.press('D',4,20); g.press('A',4,40); g.press('A',4,60)
to_menu(g,80)
print('player mon',g.peek(wPlayerMonNumber)[0])
seen=[g.peek(wEnemyMonPartyPos)[0]]
def turn():
    g.press('L',4,10); g.press('U',4,10); g.press('A',4,30); g.press('A',4,60)
    for i in range(100):
        if menu_up(g) or not g.peek(wIsInBattle)[0]: break
        g.press('A',4,20)
for t in range(int(os.environ.get('TURNS','160'))):
    g.poke(wAICount,9); g.pokes(wBattleMonHP,[1,44])
    pos=g.peek(wEnemyMonPartyPos)[0]
    if pos!=seen[-1]: seen.append(pos)
    if len(seen)>=3 and pos==0: break
    g.pokes(wEnemyMonHP,g.peek(wEnemyMonMaxHP,2))
    turn()
print('enemy positions',seen)
ea=g.peek(wPartyMon1+0x0e,3); eb=g.peek(wPartyMon1+PML+0x0e,3)
g.pokes(wEnemyMonHP,[0,1]); g.poke(wAICount,0); g.pokes(wPlayerMonStatMods,[7]*6); g.pokes(wEnemyMonStatMods,[7]*6)
kims=[]
for i in range(200):
    if os.environ.get('SHOTS'): kims.append(shotim(g))
    if not g.peek(wIsInBattle)[0] or g.peek(wEnemyMonPartyPos)[0]!=0: break
    if g.peek(wEnemyMonHP,2)==[0,0]:
        g.press('A',4,20); continue
    if menu_up(g):
        g.pokes(wEnemyMonHP,[0,1]); g.pokes(wPlayerMonStatMods,[7]*6); g.pokes(wEnemyMonStatMods,[7]*6); g.pokes(wBattleMonHP,[1,44]); g.poke(0xd04a,0)
        g.press('L',4,10); g.press('U',4,10); g.press('A',4,30); g.press('D',4,12); g.press('A',4,60)
        continue
    g.press('A',4,20)
ea2=g.peek(wPartyMon1+0x0e,3); eb2=g.peek(wPartyMon1+PML+0x0e,3)
f=lambda e:e[0]*65536+e[1]*256+e[2]
print(k,tag(),'A exp +',f(ea2)-f(ea),'B exp +',f(eb2)-f(eb))
g.close()
if kims: sheet(kims[:64],f'st/xskill_{k}_{tag()}.png')
