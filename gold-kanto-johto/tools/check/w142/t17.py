import sys,os; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
badge=int(sys.argv[1]); x=int(sys.argv[2])
t=T('gt'); g=t.g; ps=[]
def sh(): ps.append(t.s())
g.poke(0xD570, 1 if badge else 0)
t.tp(23,13,x,4); sh()
for rep in range(2):
    g.down('U'); g.wait(40); g.up('U'); g.wait(30); sh()
    for i in range(6): g.press('A',4,30); sh()
    g.wait(60); sh(); print(badge,x,'pos',g.peek(0xD9C8,2))
    if rep==0 and badge: t.tp(23,13,x,4)
sheet(ps,'/tmp/w142/gate_%d_%d.png'%(badge,x)); t.done()
