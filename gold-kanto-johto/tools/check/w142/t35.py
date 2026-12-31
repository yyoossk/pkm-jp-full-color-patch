"""連れ歩き：先頭を SP に して 4方向に 歩く"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from talk import T
sp=int(sys.argv[1]); tag=sys.argv[2]
t=T('fw'+tag); g=t.g; ps=[]
g.poke(0xD9E9,sp); g.poke(0xD9F0,sp)
t.tp(24,4,10,10,120)
for k in 'LLLDDDRRRUUU':
    g.down(k); g.wait(16); g.up(k); g.wait(10)
    ps.append(t.s('/tmp/w181/fw%s_%02d.png'%(tag,len(ps))))
t.done()
from PIL import Image
W=Image.new('RGB',(4*96,3*96))
for i,p in enumerate(ps): W.paste(Image.open(p).crop((32,32,128,128)),((i%4)*96,(i//4)*96))
W.resize((4*96*3,3*96*3),Image.NEAREST).save('/tmp/w181/fw_%s.png'%tag)
