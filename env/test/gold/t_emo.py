import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=GR(f'{r}.gbc',state=f'{r}_ng.state')
givepoke(g,'CYNDAQUIL',30)
warp(g,'ROUTE_29',30,8); g.wait(120)
M0=0xd758
for i,b in enumerate([0x0e,0x0e,0x47]): g.poke(M0+i,b)
script(g,[0x68,0,M0&255,M0>>8,0x90]); g.wait(90)
def objs():
    out=[]
    for k in range(13):
        o=g.peek(0xd1f0+k*0x28,0x12)
        if o[0]: out.append((hex(o[0]),o[0x10]-4,o[0x11]-4, o[4]&1))
    return out
print(r,'before',objs())
M=0xd750
mv=[0x0e,0x0e,0x0e,0x47]   # step LEFT ×3
for i,b in enumerate(mv): g.poke(M+i,b)
script(g,[0x74,0,0,15, 0x68,0,M&255,M>>8, 0x90]); 
ps=[]
for i in range(6): g.wait(15); ps.append(g.shot(f'o/{r}_em{i}.png'))
print(r,'after',objs())
g.press('L',8,30); g.press('L',8,30); ps.append(g.shot(f'o/{r}_em6.png')); print(r,'walk',objs())
sheet(ps,f'o/{r}_em.png',cols=7,scale=1)
