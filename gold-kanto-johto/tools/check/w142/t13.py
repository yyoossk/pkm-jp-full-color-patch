import sys,os; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T, flag
from t1h import sheet
arr=sys.argv[1]=='1'; seq=sys.argv[2]
t=T('dx'); g=t.g; ps=[]
def sh(): ps.append(t.s())
o=g.peek(0xD1AB)[0]; g.poke(0xD1AB,(o&~7)|1)
v=g.peek(0xD564)[0]; g.poke(0xD564,v|1)
for sp in map(int,os.environ.get('SPS','123').split(',')):
    k=sp-1; a=k>>3; b=1<<(k&7)
    for base in (0xDB78,0xDB98): g.poke(base+a, g.peek(base+a)[0]|b)
t.ev(0x34C, arr)
g.wait(30)
for k in seq:
    if k=='w': g.wait(60); sh(); continue
    if k=='x': sh(); continue
    g.press(k,4,20)
sh()
sheet(ps,'/tmp/w142/dx%d.png'%arr); t.done()
