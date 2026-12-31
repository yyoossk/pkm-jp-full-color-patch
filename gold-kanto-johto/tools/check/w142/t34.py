import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from talk import T
a,b,x,y=[int(v) for v in sys.argv[1:5]]; ev=[int(v,16) for v in sys.argv[5:]]
t=T('mp%d_%d'%(a,b)); g=t.g
for e in ev: t.ev(e, False)
t.tp(a,b,x,y,120); g.wait(60); t.s('/tmp/w181/mp_%d_%d.png'%(a,b)); t.done()
