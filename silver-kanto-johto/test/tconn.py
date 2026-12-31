from h import *
import sys
rom=sys.argv[1]; G,M,y,x=map(int,sys.argv[2:6]); dirs=sys.argv[6]; out=sys.argv[7]
p=H(rom=rom); g=p.g
from strong import strong
strong(g, species_list=[25])
p.warp(G,M,y,x); g.wait(60); p.snap()
for d in dirs:
    g.down(d); g.wait(16); g.up(d); g.wait(1)
    if len(sys.argv)>8: p.snap()
print('pos', p.pos())
for i in range(60): g.wait(5); p.snap()
print('pos2', p.pos())
p.sheet(out,W=12); p.close()
