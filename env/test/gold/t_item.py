# ボックスへ おくった ポケモンの もちもの（前の 相手の もちものに ならない か）：python3 t_item.py k3
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=newgame(f'{W}/{r}.gbc',f'{W}/{r}_ng.state')
def sram(a,n):
    g.poke(0,0x0a); g.poke(0x4000,1); v=g.peek(a,n); g.poke(0,0); return v
for m in ['CYNDAQUIL','PIDGEY','RATTATA','SENTRET','HOOTHOOT','ZUBAT']: givepoke(g,m,10)
g.poke(0xdccf,0xc8)
givepoke(g,'BULBASAUR',5)
print(r,'box',sram(0xad10,3),'item',hex(sram(0xad31,1)[0]))
g.poke(0xdccf,0xc8)
script(g,[0x2d,MON['PIKACHU'],5,0xad,0,0x90]); g.wait(60)
for i in range(6): g.press('B',4,30)
print(r,'box',sram(0xad10,3),'item1(新しい)',hex(sram(0xad31,1)[0]),'item2',hex(sram(0xad31+32,1)[0]))
