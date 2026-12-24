import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from h import *
rom=sys.argv[1]; tag=sys.argv[2]
g=setup(rom,'ba'+tag,[0x1f,0x05,20]+warp(24,4,6,5))
g.poke(0xdcc5,8)
g.save_state(T+'bapre%s.st'%tag); g.close()
g=go(rom,[0x5c,150,5,0x5e,0x5f,0x90],'bab'+tag,state=T+'bapre%s.st'%tag)
ims=[]
for i in range(6): g.press('A',4,30)
for i in range(30):
    tm=tilemap(g)
    if 0xed in tm[14*20:18*20]: break
    g.press('B',4,20)
ims.append(shot(g))
for k in sys.argv[3]:
    g.press(k,4,40); ims.append(shot(g))
sheet(ims,T+'ba_%s.png'%tag,cols=6,s=1)
g.save_state(T+'bamid%s.st'%tag)
