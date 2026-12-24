from lib import *
k=sys.argv[1]
g=start(k)
def mk(sp,lv):
    m=mon(sp,lv,60,60,[0x21],[30],(60,60,60,60)); e=lv**3; m[0x0e]=e>>16; m[0x0f]=(e>>8)&255; m[0x10]=e&255; return m
set_party(g,[mk(0x54,20),mk(0xa5,10),mk(0x24,10),mk(0x7b,5)])
g.pokes(wNumBagItems,[1,0x4b,1,0xff])
for i,n in enumerate(['ピカチュウ','コラッタ','ポッポ','キャタピー']): set_nick(g,i,n)
g.poke(wCurOpponent,0xc8+1); g.poke(wTrainerNo,1)
for i in range(100):
    if g.peek(wIsInBattle)[0]: break
    g.wait(10)
to_menu(g)
g.pokes(wEnemyMonHP,[0,1])
ims=[]
g.press('A',4,30); g.press('A',4,60)
fainted=False
for i in range(80):
    if g.peek(wEnemyMonHP,2)==[0,0]: fainted=True
    if menu_up(g):
        if fainted: break
        g.pokes(wEnemyMonHP,[0,1]); g.press('A',4,30); g.press('A',4,60); continue
    g.press('A',4,40)
    if fainted: ims.append(shotim(g))
    t=bytes(g.peek(0xc3a0+20*14,80))
    if not g.peek(wIsInBattle)[0]: break
sheet(ims,f'st/expalln_{k}_{tag()}.png',10); print(k,tag(),len(ims)); g.close()
