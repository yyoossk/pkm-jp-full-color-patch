from h import *
import sys
rom=sys.argv[1]; out=sys.argv[2]
for sp in (6,25,76,137,131):
    p=H(rom=rom); g=p.g
    g.poke(0xD9E8,1); g.poke(0xD9E9,sp); g.poke(0xD9EA,0xFF)
    g.poke(0xD9F0,sp); g.poke(0xD9F0+31,30)
    for k,v in ((34,80),(36,80)): g.poke(0xD9F0+k,0); g.poke(0xD9F0+k+1,v)
    p.warp(17,5,20,20)
    for k in 'RRDDLLUU':
        p.step(k); g.wait(8); p.snap()
    p.sheet('%s_%d.png'%(out,sp),W=8); p.close()
