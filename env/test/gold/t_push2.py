import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=GR(f'{r}.gbc',state=f'{r}_ng.state')
givepoke(g,'CYNDAQUIL',30)
warp(g,'NEW_BARK_TOWN',3,6); g.wait(60)
g.press('U',8,20); g.press('U',8,40)
M=0xd750
mv=[0x01,0x0c,0x47, 0x01,0x3b,0x30,0x3a,0x47]
for i,b in enumerate(mv): g.poke(M+i,b)
script(g,[0x68,0,M&255,M>>8, 0x68,0,(M+3)&255,(M+3)>>8, 0x90])
log=[]
for i in range(30):
    g.wait(4)
    p=g.peek(0xd1f0,0x12); f=g.peek(0xd1f0+0x28*3,0x12)
    log.append((p[0x11],p[7],f[0x11],f[7],g.peek(0xd150,1)[0],g.peek(0xd1e7,2)))
print(r,log)
