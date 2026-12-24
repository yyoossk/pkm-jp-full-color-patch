import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from h import *
rom=sys.argv[1]; tag=sys.argv[2]
g=setup(rom,'lv'+tag,warp(24,4,6,5))
e=6457; g.pokes(0xdca5+8,[e>>16,(e>>8)&255,e&255]); g.poke(0xdcc5,8); g.poke(0xdca5+2,0x34)
g.save_state(T+'lvpre%s.st'%tag); g.close()
g=go(rom,[0x5c,19,2,0x5e,0x5f,0x90],'lvb'+tag,state=T+'lvpre%s.st'%tag)
ims=[]
for i in range(60):
    g.press('A',4,25)
    if g.peek(0xdca5+0x1f)[0]==21: break
g.wait(40); ims.append(shot(g))
sheet(ims,T+'lv3_%s.png'%tag,cols=1)
