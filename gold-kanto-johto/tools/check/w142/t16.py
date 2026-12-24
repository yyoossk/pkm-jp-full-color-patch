import sys,os; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
seq=sys.argv[1]; bad=int(sys.argv[2],16)
t=T('tc'); g=t.g; ps=[]
def sh(): ps.append(t.s())
g.poke(0xD56F,0xFF); g.poke(0xD570,bad); t.ev(0x34C)
g.wait(30)
for k in seq:
    if k=='w': g.wait(60); sh(); continue
    g.press(k,4,20)
sh()
sheet(ps,'/tmp/w142/tc_%02x.png'%bad); t.done()
