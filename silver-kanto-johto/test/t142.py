from h import *
from strong import strong
import sys
which=sys.argv[1]
def talk(p, n=40, every=6, pe=6):
    g=p.g; g.press('A',4,10)
    for i in range(n):
        g.wait(every); p.snap()
        if i%pe==pe-1: g.press('A',4,2)
if which=='stairs':
    p=H(); g=p.g
    for (M,y,x) in ((31,1,14),(29,1,16),(27,1,24),(24,1,None)):
        pass
    p.warp(26,31,1,14); p.snap(); g.down('U'); g.wait(40); g.up('U'); g.wait(80); p.snap(); print('9F up', p.pos())
    p.warp(26,31,1,16); p.snap(); g.down('U'); g.wait(40); g.up('U'); g.wait(80); p.snap(); print('9F up2', p.pos())
    p.sheet('st.png',W=4); p.close()
if which=='report':
    p=H(); g=p.g
    for (y,x,d) in ((6,23,'R'),(5,24,'D')):
        p.warp(26,27,y,x); g.press(d,2,10); p.snap(); talk(p,30,6,4)
    p.sheet('rep.png',W=10); p.close()
if which=='oldman':
    p=H(); g=p.g; strong(g, species_list=[113,6])
    p.warp(21,4,17,22); g.press('U',2,10); p.snap()
    g.press('A',4,10)
    for i in range(80):
        g.wait(6); p.snap()
        if i%5==4: g.press('A',4,2)
    print('flag9c4',p.isflag(0x9C4), 'moves', g.peek(0xD9F2,4))
    g.press('A',4,10)
    for i in range(30):
        g.wait(6); p.snap()
        if i%5==4: g.press('A',4,2)
    p.sheet('om.png',W=10); p.close()
if which=='prize':
    p=H(); g=p.g; strong(g, species_list=[130,6])
    g.poke(0xD9F0+4,0); g.poke(0xD9F0+5,0)
    g.poke(0xD5D4,1); g.poke(0xD5D5,0x36); g.poke(0xD5D6,0xFF)
    g.poke(0xD56D,0x27); g.poke(0xD56E,0x10)
    p.warp(21,20,2,2); g.press('U',2,10); p.snap()
    g.press('A',4,10)
    seq='A'*6
    for i in range(120):
        g.wait(6); p.snap()
        if i%5==4: g.press('A',4,2)
    print('coins', g.peek(0xD56D,2), 'moves', g.peek(0xD9F2,4))
    p.sheet('prize.png',W=10); p.close()
if which=='gate':
    for badge in (0,0xFF):
        p=H(); g=p.g; g.poke(0xD570,badge)
        p.warp(23,13,3,9); p.snap(); p.step('U')
        for i in range(50):
            g.wait(6); p.snap()
            if i%6==5: g.press('A',4,2)
        print('gate',badge,p.pos())
        p.sheet('gate_%d.png'%badge,W=10); p.close()
