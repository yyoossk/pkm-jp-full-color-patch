import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
t=T('hi'); g=t.g; ps=[]
def sh(): ps.append(t.s())
o=g.peek(0xD1AB)[0]; g.poke(0xD1AB,(o&~7)|1)
for (a,b,x,y) in [(26,29,12,4),(26,33,2,16),(26,35,10,13)]:
    t.tp(a,b,x,y); t.face('U'); g.wait(30); print((a,b),'music',hex(g.peek(0xC19D)[0]), hex(g.peek(0xC001)[0]))
    g.press('A',4,40); sh()
    for i in range(5): g.press('A',4,30); sh()
    for i in range(4): g.press('B',4,30)
    sh()
print('bag', g.peek(0xD5AA,10))
t.tp(7,10,4,10); g.wait(60); print('plant music', hex(g.peek(0xC19D)[0]))
t.tp(25,10,10,10); g.wait(60); print('1F music', hex(g.peek(0xC19D)[0]))
g.rec('/tmp/w142/mus'); g.wait(300); g.stop()
sheet(ps,'/tmp/w142/hidden.png'); t.done()
import numpy as np
a=np.fromfile('/tmp/w142/mus.pcm',dtype=np.int16); print('audio rms', float(np.sqrt((a.astype(float)**2).mean())))
