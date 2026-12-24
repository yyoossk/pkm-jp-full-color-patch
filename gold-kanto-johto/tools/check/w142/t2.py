import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
t=T('s2'); g=t.g; ps=[]
t.tp(26,26,26,3,wait=200); ps.append(t.s()); print(g.peek(0xD9C6,4))
g.down('U'); 
for i in range(8): g.wait(10); ps.append(t.s()); print(g.peek(0xD9C6,4))
g.up('U'); g.wait(100); ps.append(t.s()); print(g.peek(0xD9C6,4))
sheet(ps,'/tmp/w142/s2.png'); t.done()
