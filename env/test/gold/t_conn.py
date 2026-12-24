import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=GR(f'{r}.gbc',state=f'{r}_ng.state')
givepoke(g,'CYNDAQUIL',30)
warp(g,'ROUTE_39',10,30); g.wait(120)
M=0xd758
def walk(d,n):
    for i,b in enumerate([d]*n+[0x47]): g.poke(M+i,b)
    script(g,[0x68,0,M&255,M>>8,0x90]); g.wait(16*n+40)
walk(0x0c,6); g.shot(f'o/{r}_c1.png'); print(r,'olv',g.peek(0xd04f,24),tilecheck(g))
g.rec(f'o/{r}_conn')
walk(0x0d,10); walk(0x0d,6)
g.stop(); g.shot(f'o/{r}_c2.png'); print(r,'r39',g.peek(0xd04f,24),tilecheck(g))
walk(0x0d,7); g.shot(f'o/{r}_c3.png'); print(r,'top',tilecheck(g))
