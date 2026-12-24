import sys,os; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
rom=sys.argv[1]; tag=sys.argv[2]
t=T('pc'+tag,rom=rom); g=t.g; ps=[]
def sh(): ps.append(t.s())
o=g.peek(0xD1AB)[0]; g.poke(0xD1AB,(o&~7)|1)
g.pokes(0xD5AA,[1,0x0D,5,0xFF]); g.poke(0xDA10,0x40)
g.wait(30)
for k in 'SwDAwwAwAw':
    if k=='w': g.wait(40); continue
    g.press(k,4,20)
sh()
g.press('A',4,0)
for i in range(30): g.wait(1); sh()
sheet(ps,'/tmp/w142/pc_%s.png'%tag); t.done()
