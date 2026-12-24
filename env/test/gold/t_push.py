import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=GR(f'{r}.gbc',state=f'{r}_ng.state')
givepoke(g,'CYNDAQUIL',30)
warp(g,'NEW_BARK_TOWN',3,6); g.wait(60)
g.wait(60); g.press('U',8,30); g.press('U',8,40)
def objs():
    out=[]
    for k in range(13):
        o=g.peek(0xd1f0+k*0x28,0x12)
        if o[0] in (1,0xe2): out.append((hex(o[0]),o[0x10]-4,o[0x11]-4, o[4]&1))
    return out
print(r,'before',objs())
M=0xd750
mv=[0x01,0x0c,0x47, 0x01,0x3b,0x30,0x3a,0x47]
for i,b in enumerate(mv): g.poke(M+i,b)
script(g,[0x68,0,M&255,M>>8, 0x68,0,(M+3)&255,(M+3)>>8, 0x90]); g.wait(120)
ps=[g.shot(f'o/{r}_p0.png')]; print(r,'after',objs())
g.wait(60); print(r,'after2',objs())
g.press('D',8,30); ps.append(g.shot(f'o/{r}_p1.png')); print(r,'walk',objs())
g.press('L',8,30); ps.append(g.shot(f'o/{r}_p2.png')); print(r,'walk2',objs())
sheet(ps,f'o/{r}_p.png',cols=3,scale=2)
