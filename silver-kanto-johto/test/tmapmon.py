from h import *
import sys
rom=sys.argv[1]; G,M,y,x=map(int,sys.argv[2:6]); out=sys.argv[6]
flags=[int(a,16) for a in sys.argv[7:]]
p=H(rom=rom); g=p.g
for f in flags: p.flag(f, False)
p.warp(G,M,y,x); g.wait(90); p.snap()
for i in range(8): g.wait(20); p.snap()
p.sheet(out,W=9); p.close()
