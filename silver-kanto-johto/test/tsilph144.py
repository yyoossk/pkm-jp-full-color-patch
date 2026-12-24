from h import *
from strong import strong
import sys
which=sys.argv[1]
def talk(p, n=30):
    g=p.g; g.press('A',4,10)
    for i in range(n):
        g.wait(6); p.snap()
        if i%5==4: g.press('A',4,2)
if which=='items':
    p=H(); g=p.g; strong(g, species_list=[25])
    for (M,y,x) in ((27,4,12),(31,16,2),(33,13,10)):
        p.warp(26,M,y,x); g.wait(30); g.press('U',2,10); p.snap(); talk(p,18)
        for k in range(4): g.press('B',4,30)
    print('items', g.peek(0xD5AA,8))
    p.sheet('s144items.png',W=10); p.close()
if which in ('gioR','gioD'):
    p=H(); g=p.g; strong(g)
    g.poke(0xD56F,0xFF); g.poke(0xD570,0xFF)
    if which=='gioR': p.warp(26,33,12,8); g.wait(30); p.step('L')
    else: p.warp(26,33,13,5); g.wait(30); p.snap(); p.step('R'); p.snap(); print('pos',p.pos())
    for i in range(1200):
        g.press('A',3,10)
        hp=g.peek(0xD0F1,4)
        if hp[2]|hp[3] and (hp[0]|hp[1])>1: g.poke(0xD0F1,0); g.poke(0xD0F2,1)
        if g.peek(0xCB14,2)==[3,0xE7]: g.poke(0xCB12,3); g.poke(0xCB13,0xE7); g.poke(0xCB10,0)
        if i<60 or i%20==0: p.snap()
        if p.isflag(0x0C2B): break
    for k in range(40): g.wait(3); p.snap()
    print(which, i, p.isflag(0x0C2B), p.pos())
    p.ims=p.ims[:60]+p.ims[-60:]
    p.sheet('s144_%s.png'%which,W=10); p.close()
