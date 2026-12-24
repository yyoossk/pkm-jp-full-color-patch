import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=GR(f'{r}.gbc',state=f'{r}_ng.state')
givepoke(g,'CYNDAQUIL',30)
setev(g,'EVENT_RIVAL_NEW_BARK_TOWN',0)
warp(g,'NEW_BARK_TOWN',3,6); g.wait(60)
g.press('U',8,20); g.press('U',8,20); g.press('U',8,30)
ps=[g.shot(f'o/{r}_nb0.png')]
print(r,'player',g.peek(0xd200,2))
g.press('A',4,30)
for i in range(30): g.press('A',4,10)
g.wait(120)
ps.append(g.shot(f'o/{r}_nb1.png'))
def objs():
    out=[]
    for k in range(13):
        o=g.peek(0xd1f0+k*0x28,0x12)
        if o[0]: out.append((k,hex(o[0]),o[0x10],o[0x11]))
    return out
print(r,objs())
g.press('D',8,30); ps.append(g.shot(f'o/{r}_nb2.png')); print(r,objs())
sheet(ps,f'o/{r}_nb.png',cols=3,scale=2)
