import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from h import *
from PIL import Image
rom=sys.argv[1]; tag=sys.argv[2]
g=setup(rom,'r27'+tag,warp(24,2,21,10))
walk(g,'L',1); walk(g,'L',1)
for i in range(30):
    g.press('B',4,30)
g.wait(60); ims=[shot(g)]
for d in sys.argv[3]:
    walk(g,d,1); ims.append(shot(g)); print(d,pos(g),[o for o in objs(g) if o[1] in (226,58)])
sheet([im.crop((16,8,144,120)) for im in ims],T+'r27_%s.png'%tag,cols=6,s=2)
