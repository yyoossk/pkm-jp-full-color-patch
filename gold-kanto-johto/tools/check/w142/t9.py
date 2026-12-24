import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
t=T('om2'); g=t.g; ps=[]
def sh(): ps.append(t.s())
t.ev(0x9C4)
t.tp(21,4,22,17); t.face('U'); sh()
g.press('A',4,60); sh()
for i in range(8): g.press('A',4,40); sh()
print(g.peek(0xD9C6,4))
sheet(ps,'/tmp/w142/om3.png'); t.done()
