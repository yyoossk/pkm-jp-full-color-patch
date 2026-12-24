from h import *
import sys
rom=sys.argv[1]
def meas(G,M,y,x,n=6):
    for key in 'URDL':
        p=H(rom=rom); g=p.g
        p.warp(G,M,y,x); g.wait(60)
        g.down(key); t=[]; last=None
        for f in range(16*n+40):
            g.wait(1); c=g.peek(0xD9C8,2)
            if c!=last: t.append(f); last=c
        g.up(key); p.close()
        d=[b-a for a,b in zip(t[1:],t[2:])]
        if len(d)>=3: return key,d
    return None
print('dojo', meas(25,3,8,5))
print('silph1F', meas(25,10,4,1))
print('route', meas(24,3,8,8))
