# ボックスに おくった シャッキーを 手持ちに 入れて、つぎの 日に マニアに 返せるか
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=newgame(f'{W}/{r}.gbc',f'{W}/{r}_ng.state')
def sram(a,n):
    g.poke(0,0x0a); g.poke(0x4000,1); v=g.peek(a,n); g.poke(0,0); return v
for m in ['CYNDAQUIL','PIDGEY','RATTATA','SENTRET','HOOTHOOT','ZUBAT']: givepoke(g,m,10)
warp(g,'MANIAS_HOUSE',2,5); g.wait(60)
g.press('U',2,20)
for i in range(40): g.press('A',4,30)
for i in range(6): g.press('B',4,30)
print('box',sram(0xad10,2))
# ボックスの ツボツボを 手持ちの 6匹めに（パソコンで つれだした ときと 同じ 形）
bm=sram(0xad30,32); ot=sram(0xad10+1+31+32*30,6); nk=sram(0xad10+1+31+32*30+6*30,6)
P=0xd9f0+5*48
for i,b in enumerate(bm): g.poke(P+i,b)
g.poke(P+0x22,0); g.poke(P+0x23,40); g.poke(P+0x24,0); g.poke(P+0x25,40)  # HP 40/40
g.poke(0xd9e9+5,0xd5)
for i,b in enumerate(ot): g.poke(0xdb10+5*6+i,b)
for i,b in enumerate(nk): g.poke(0xdb34+5*6+i,b)
n=g.peek(0xd92e,1)[0]; g.poke(0xd92e,n&~0x20)          # つぎの 日
ps=[]
g.press('U',2,20)
for i in range(20):
    g.press('A',4,30)
    if g.peek(0xc3a0+20,1)[0]==0xed and g.peek(0xc3a0+20*16+1,2)!=[0x7f,0x7f]: break
print('menu at',i,hex(g.peek(0xc3a0+20,1)[0]))
for k in range(5): g.press('D',4,12)
ps.append(g.shot(f'{W}/o/shk_sel.png'))
for k in range(10):
    g.press('A',4,30); ps.append(g.shot(f'{W}/o/shk_b{k}.png'))
print('party after',g.peek(0xd9e8,1), [hex(x) for x in g.peek(0xd9e9,7)])
sheet(ps,f'{W}/o/shk.png',cols=6)
