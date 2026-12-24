import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
tag=sys.argv[1]; mp=sys.argv[2]; x=int(sys.argv[3]); y=int(sys.argv[4]); d=int(sys.argv[5],16); evs=sys.argv[6:]
g=GR(f'{W}/k1.gbc',state=f'{W}/k1_ng.state')
givepoke(g,'CYNDAQUIL',30)
for e in evs: setev(g,e,0)
warp(g,mp,x,y); g.wait(120)
M=0xd758
for i,b in enumerate([d,0x47]): g.poke(M+i,b)
script(g,[0x68,0,M&255,M>>8,0x90]); g.wait(60)
g.shot(f'{W}/o/pic_{tag}.png')
